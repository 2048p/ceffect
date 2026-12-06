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
#include "python/buffers.h"
#include "python/out_params.h"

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
    explicit CefPyRefPtrArgument(CefPyRefPtr& target) : target_(target), value_(target.As<T>())
    {
    }

    operator CefRefPtr<T>&()
    {
        return value_;
    }

    void
    Finish()
    {
        target_.Set(pybind11::cast(value_));
    }

private:
    CefPyRefPtr& target_;
    CefRefPtr<T> value_;
};

// A std::vector, std::map or std::multimap& that the call writes to the list or dict Python passed.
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
        container_.attr(kIsCefPyDict<T> ? "update" : "extend")(value_);
    }

private:
    Python container_;
    T      value_;
};

// What Python passes for a parameter CEF declares as T, and what the call gets from it.
template <class Python>
struct CefPyArgumentAs
{
    using Type = Python;

    static Python&&
    Pass(Python& value)
    {
        return static_cast<Python&&>(value);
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

template <>
struct CefPyArgument<void*> : CefPyArgumentAs<CefPyBuffer<void>>
{
};

template <>
struct CefPyArgument<const void*> : CefPyArgumentAs<CefPyBuffer<const void>>
{
};

template <class T>
struct CefPyArgument<CefRefPtr<T>&>
{
    using Type = CefPyRefPtr&;

    static CefPyRefPtrArgument<T>
    Pass(CefPyRefPtr& value)
    {
        return CefPyRefPtrArgument<T>(value);
    }
};

template <class T>
    requires kIsCefPyContainer<T>
struct CefPyArgument<T&>
{
    using Type = typename CefPyContainerArgument<T>::Python;

    static CefPyContainerArgument<T>
    Pass(Type& value)
    {
        return CefPyContainerArgument<T>(value);
    }
};

// Keeps the GIL during the call, CefPyWrap<pybind11::gil_scoped_release> releases it.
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

// Translates the arguments, calls CEF and writes what it gave back to Python's objects.
template <class Guard, class Return, class... Args, class Function>
Return
CefPyInvoke(Function&& function, typename CefPyArgument<Args>::Type&... args)
{
    CefPyCheckBufferSizes(args...);

    std::tuple<decltype(CefPyArgument<Args>::Pass(args))...> passed(CefPyArgument<Args>::Pass(args)...);

    auto call = [&]() -> Return
    {
        [[maybe_unused]] Guard guard;
        return std::apply(std::forward<Function>(function), std::move(passed));
    };

    auto finish = [&] { std::apply([](auto&... arguments) { (CefPyFinish(arguments), ...); }, passed); };

    if constexpr (std::is_void_v<Return>)
    {
        call();
        finish();
    }
    else
    {
        Return result = call();
        finish();
        return result;
    }
}

// CEF's own method or function, with the arguments only Python's types can stand for translated.
template <class Guard = CefPyNoGuard, class Class, class Return, class... Args>
auto
CefPyWrap(Return (Class::*method)(Args...))
{
    return [method](Class& self, typename CefPyArgument<Args>::Type... args) -> Return
    {
        return CefPyInvoke<Guard, Return, Args...>([&](auto&&... values) -> Return
        {
            return (self.*method)(std::forward<decltype(values)>(values)...);
        }, args...);
    };
}

template <class Guard = CefPyNoGuard, class Return, class... Args>
auto
CefPyWrap(Return (*function)(Args...))
{
    return [function](typename CefPyArgument<Args>::Type... args) -> Return
    {
        return CefPyInvoke<Guard, Return, Args...>(function, args...);
    };
}
