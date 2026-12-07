// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <array>
#include <optional>
#include <tuple>
#include <type_traits>
#include <utility>

// What Python returned, nothing when it raised or didn't override the method.
template <class Return>
using CefPyResult = std::conditional_t<
    std::is_void_v<Return>,
    void,
    std::optional<Return>>;

// An exception can't go back through CEF, it's reported as unraisable.
inline void
CefPyReportException(const char* name)
{
    pybind11::detail::try_translate_exceptions();
    PyErr_WriteUnraisable(pybind11::str(name).ptr());
}

// An argument as Python gets it, through its own ToPython() or pybind11's caster.
template <class T>
pybind11::object
CefPyToPython(T& argument)
{
    if constexpr (requires { argument.ToPython(); })
        return argument.ToPython();
    else
        return pybind11::reinterpret_steal<pybind11::object>(
            pybind11::detail::make_caster<T>::cast(
                argument,
                pybind11::return_value_policy::automatic_reference,
                nullptr));
}

// What a call into Python gets. Whatever CEF only lends for the call is given
// back when it returns: out-parameters are written to CEF's and memory is
// released, so Python can keep anything it got.
template <class... Args>
class CefPyCallArguments
{
public:
    explicit CefPyCallArguments(const char* name, Args&... call_arguments)
        : objects_{CefPyToPython(call_arguments)...},
          name_(name),
          arguments_(call_arguments...)
    {
    }

    ~CefPyCallArguments()
    {
        [&]<size_t... I>(std::index_sequence<I...>)
        {
            (Finish(std::get<I>(arguments_), objects_[I]), ...);
        }(std::index_sequence_for<Args...>());
    }

    // Its exception is reported here, before anything is given back, its
    // traceback still holds the arguments.
    pybind11::object
    Call(pybind11::handle function) const
    {
        try
        {
            return std::apply(function, objects_);
        }
        catch (...)
        {
            CefPyReportException(name_);
            return pybind11::object();
        }
    }

private:
    template <class T>
    void
    Finish(T& argument, pybind11::handle argument_object) const
    {
        if constexpr (requires { argument.Finish(argument_object); })
        {
            try
            {
                argument.Finish(argument_object);
            }
            catch (...)
            {
                CefPyReportException(name_);
            }
        }
    }

    std::array<pybind11::object, sizeof...(Args)> objects_;
    const char*                             name_;
    std::tuple<Args&...>                    arguments_;
};

// Nothing comes back when the call raised.
template <class Return = void, class... Args>
CefPyResult<Return>
CefPyCall(pybind11::handle function, const char* name, Args&&... call_arguments)
{
    try
    {
        CefPyCallArguments<std::remove_reference_t<Args>...> arguments(
            name,
            call_arguments...);

        pybind11::object returned_object = arguments.Call(function);

        if constexpr (!std::is_void_v<Return>)
        {
            if (!returned_object)
                return std::nullopt;

            return returned_object.template cast<Return>();
        }
    }
    catch (...)
    {
        CefPyReportException(name);
    }

    if constexpr (!std::is_void_v<Return>)
        return std::nullopt;
}
