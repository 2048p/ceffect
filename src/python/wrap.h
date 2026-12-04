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

namespace py = pybind11;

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
        target_.Set(py::cast(value_));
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
    static constexpr bool kIsDict = requires { typename T::mapped_type; } && !std::is_same_v<T, std::multimap<typename T::key_type, typename T::mapped_type>>;

    using Python = std::conditional_t<kIsDict, py::dict, py::list>;

    explicit CefPyContainerArgument(Python container) : container_(std::move(container)), value_(container_.template cast<T>())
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
        container_.attr(kIsDict ? "update" : "extend")(value_);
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

