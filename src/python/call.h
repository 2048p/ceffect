// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <array>
#include <exception>
#include <optional>
#include <tuple>
#include <type_traits>
#include <utility>

// What Python returned, nothing when it raised or didn't override the method.
template <class Return>
using CefPyResult = std::conditional_t<std::is_void_v<Return>, void, std::optional<Return>>;

// An exception can't go back through CEF, it's reported as unraisable.
inline void
CefPyReportException(const char* name)
{
    try
    {
        throw;
    }
    catch (pybind11::error_already_set& error)
    {
        error.discard_as_unraisable(name);
    }
    catch (const pybind11::builtin_exception& error)
    {
        error.set_error();
        PyErr_WriteUnraisable(pybind11::str(name).ptr());
    }
    catch (const std::exception& error)
    {
        PyErr_SetString(PyExc_RuntimeError, error.what());
        PyErr_WriteUnraisable(pybind11::str(name).ptr());
    }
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
            pybind11::detail::make_caster<T>::cast(argument, pybind11::return_value_policy::automatic_reference, nullptr));
}

// What a call into Python gets. Whatever CEF only lends for the call is given back when it returns: out-parameters
// are written to CEF's and memory is released, so Python can keep anything it got.
template <class... Args>
class CefPyCallArguments
{
public:
    explicit CefPyCallArguments(const char* name, Args&... args)
        : objects_{CefPyToPython(args)...}, name_(name), arguments_(args...)
    {
    }

    ~CefPyCallArguments()
    {
        [&]<size_t... I>(std::index_sequence<I...>)
        {
            (Finish(std::get<I>(arguments_), objects_[I]), ...);
        }(std::index_sequence_for<Args...>());
    }

    // Its exception is reported here, before anything is given back, its traceback still holds the arguments.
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
    Finish(T& argument, pybind11::handle object) const
    {
        if constexpr (requires { argument.Finish(object); })
        {
            try
            {
                argument.Finish(object);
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
CefPyCall(pybind11::handle function, const char* name, Args&&... args)
{
    try
    {
        CefPyCallArguments<std::remove_reference_t<Args>...> arguments(name, args...);

        pybind11::object result = arguments.Call(function);

        if constexpr (!std::is_void_v<Return>)
        {
            if (result)
                return result.template cast<Return>();
        }
    }
    catch (...)
    {
        CefPyReportException(name);
    }

    if constexpr (!std::is_void_v<Return>)
        return std::nullopt;
}
