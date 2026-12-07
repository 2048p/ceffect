// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <map>
#include <tuple>
#include <type_traits>
#include <utility>
#include <vector>

#include "include/cef_base.h"
#include "python/cefpy_buffers.h"
#include "python/cefpy_out_params.h"

template <class T>
constexpr bool kIsCefPyWritable = std::is_arithmetic_v<T> && !std::is_const_v<T>;

template <class T>
constexpr bool kIsCefPyContainer = false;

template <class... T>
constexpr bool kIsCefPyContainer<std::vector<T...>> = true;

template <class... T>
constexpr bool kIsCefPyContainer<std::map<T...>> = true;

template <class... T>
constexpr bool kIsCefPyContainer<std::multimap<T...>> = true;

template <class T>
constexpr bool kIsCefPyDict = false;

template <class... T>
constexpr bool kIsCefPyDict<std::map<T...>> = true;

// A CefRefPtr<T>& that the call writes to the CefRefPtr Python passed.
template <class T>
class CefPyRefPtrArgument
{
public:
    explicit CefPyRefPtrArgument(CefPyRefPtr& target)
        : target_(target), value_(target.As<T>())
    {
    }

    operator CefRefPtr<T>&()
    {
        return value_;
    }

    void
    Finish()
    {
        target_.value = pybind11::cast(value_);
    }

private:
    CefPyRefPtr& target_;
    CefRefPtr<T> value_;
};

// A std::vector, std::map or std::multimap& that the call writes to the list
// or dict Python passed.
template <class T>
class CefPyContainerArgument
{
public:
    using Python = std::conditional_t<kIsCefPyDict<T>, pybind11::dict, pybind11::list>;

    explicit CefPyContainerArgument(Python container)
        : container_(std::move(container)), value_(container_.template cast<T>())
    {
    }

    operator T&()
    {
        return value_;
    }

    void
    Finish()
    {
        container_.attr("clear")();

        if constexpr (kIsCefPyDict<T>)
            for (const auto& [key, item] : value_)
                container_[pybind11::cast(key)] = item;
        else
            for (const auto& item : value_)
                container_.append(item);
    }

private:
    Python container_;
    T      value_;
};

// What Python passes for a parameter CEF declares as T, and what the call gets from it.
template <class Python, class Passed = Python&&>
struct CefPyArgumentAs
{
    using Type = Python;

    static Passed
    Pass(Python& python_argument)
    {
        return static_cast<Passed>(python_argument);
    }
};

template <class T>
struct CefPyArgument : CefPyArgumentAs<T>
{
};

template <>
struct CefPyArgument<CefString&> : CefPyArgumentAs<CefPyString&>
{
};

template <class T>
    requires kIsCefPyWritable<T>
struct CefPyArgument<T&> : CefPyArgumentAs<CefPyCType<T>>
{
};

template <class T>
    requires kIsCefPyWritable<T>
struct CefPyArgument<T*> : CefPyArgumentAs<CefPyCType<T>>
{
};

template <class T>
    requires std::is_void_v<T>
struct CefPyArgument<T*> : CefPyArgumentAs<CefPyBuffer<T>>
{
};

template <class T>
struct CefPyArgument<CefRefPtr<T>&>
    : CefPyArgumentAs<CefPyRefPtr&, CefPyRefPtrArgument<T>>
{
};

template <class T>
    requires kIsCefPyContainer<T>
struct CefPyArgument<T&>
    : CefPyArgumentAs<
          typename CefPyContainerArgument<T>::Python,
          CefPyContainerArgument<T>>
{
};

// Keeps the GIL during the call, CefPyWrap<pybind11::gil_scoped_release>
// releases it.
struct CefPyNoGuard
{
};

template <class T>
void
CefPyFinish(T& argument)
{
    if constexpr (requires { argument.Finish(); })
        argument.Finish();
}

// Translates the arguments, calls CEF and writes what it gave back to
// Python's objects.
template <class Guard, class Return, class... Args, class Function>
Return
CefPyInvoke(
    Function&& function,
    typename CefPyArgument<Args>::Type&... python_arguments)
{
    CefPyCheckBufferSizes(python_arguments...);

    std::tuple<decltype(CefPyArgument<Args>::Pass(python_arguments))...>
        passed_arguments(CefPyArgument<Args>::Pass(python_arguments)...);

    auto call_cef = [&]() -> Return
    {
        [[maybe_unused]] Guard guard;

        return std::apply(std::forward<Function>(function), std::move(passed_arguments));
    };

    auto finish_arguments = [&]
    {
        std::apply(
            [](auto&... cef_arguments)
            {
                (CefPyFinish(cef_arguments), ...);
            },
            passed_arguments);
    };

    if constexpr (std::is_void_v<Return>)
    {
        call_cef();
        finish_arguments();
    }
    else
    {
        Return cef_return = call_cef();

        finish_arguments();

        return cef_return;
    }
}

// CEF's own method or function, with the arguments only Python's types can stand for translated.
template <class Guard = CefPyNoGuard, class Class, class Return, class... Args>
auto
CefPyWrap(Return (Class::*method)(Args...))
{
    return [method](
               Class& self,
               typename CefPyArgument<Args>::Type... python_arguments) -> Return
    {
        return CefPyInvoke<Guard, Return, Args...>(
            [&](auto&&... cef_arguments) -> Return
            {
                return (self.*method)(std::forward<decltype(cef_arguments)>(cef_arguments)...);
            },
            python_arguments...);
    };
}

template <class Guard = CefPyNoGuard, class Return, class... Args>
auto
CefPyWrap(Return (*function)(Args...))
{
    return [function](
               typename CefPyArgument<Args>::Type... python_arguments) -> Return
    {
        return CefPyInvoke<Guard, Return, Args...>(function, python_arguments...);
    };
}
