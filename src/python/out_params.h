// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>
#include <pybind11/gil_safe_call_once.h>

#include <cstdint>
#include <type_traits>
#include <utility>

#include "include/cef_base.h"
#include "python/type_casters.h"

namespace pybind11::detail
{
    template <class T>
    constexpr auto
    ctypes_name()
    {
        if constexpr (std::is_same_v<T, bool>)
            return const_name("c_bool");
        else if constexpr (std::is_same_v<T, int>)
            return const_name("c_int");
        else if constexpr (std::is_same_v<T, uint32_t>)
            return const_name("c_uint32");
        else if constexpr (std::is_same_v<T, int64_t>)
            return const_name("c_int64");
        else if constexpr (std::is_same_v<T, uint64_t>)
            return const_name("c_uint64");
        else if constexpr (std::is_same_v<T, float>)
            return const_name("c_float");
        else if constexpr (std::is_same_v<T, double>)
            return const_name("c_double");
    }
}

// A T& or T* Python passes as the ctypes object holding it.
template <class T>
struct CefPyCType
{
    static pybind11::handle
    Type()
    {
        PYBIND11_CONSTINIT static pybind11::gil_safe_call_once_and_store<pybind11::object> storage;

        return storage
            .call_once_and_store_result([]() -> pybind11::object
            {
                return pybind11::module_::import("ctypes").attr(pybind11::detail::ctypes_name<T>().text);
            })
            .get_stored();
    }

    operator T&() const
    {
        return *pointer;
    }

    operator T*() const
    {
        return pointer;
    }

    T* pointer = nullptr;
};

// A CefString& out-parameter, Python sets |value| and CEF gets it back.
struct CefPyString
{
    CefPyString() = default;

    explicit CefPyString(const CefString& value) : string(value)
    {
    }

    operator CefString&()
    {
        return string;
    }

    CefString string;
};

// A CefRefPtr<T>& out-parameter, Python sets |value| and CEF gets it back.
class CefPyRefPtr
{
public:
    CefPyRefPtr() = default;

    explicit CefPyRefPtr(pybind11::object value) : value_(std::move(value))
    {
    }

    pybind11::object
    Get() const
    {
        return value_ ? value_ : pybind11::none();
    }

    void
    Set(pybind11::handle value)
    {
        value_ = pybind11::reinterpret_borrow<pybind11::object>(value);
    }

    template <class T>
    CefRefPtr<T>
    As() const
    {
        pybind11::object value = Get();
        return value.is_none() ? nullptr : value.cast<CefRefPtr<T>>();
    }

private:
    pybind11::object value_;
};

template <class T>
constexpr bool kIsCefRefPtr = false;

template <class T>
constexpr bool kIsCefRefPtr<CefRefPtr<T>> = true;

// A T& CEF passes to Python. Python gets a copy of its own, written to CEF's when the call returns.
template <class T>
class CefPyOut
{
public:
    explicit CefPyOut(T& target) : target_(target)
    {
    }

    pybind11::object
    ToPython() const
    {
        if constexpr (std::is_arithmetic_v<T>)
            return CefPyCType<T>::Type()(target_);
        else if constexpr (std::is_same_v<T, CefString>)
            return pybind11::cast(CefPyString(target_));
        else if constexpr (kIsCefRefPtr<T>)
            return pybind11::cast(CefPyRefPtr(pybind11::cast(target_)));
        else
            return pybind11::cast(target_, pybind11::return_value_policy::copy);
    }

    void
    Finish(pybind11::handle object) const
    {
        if constexpr (std::is_arithmetic_v<T>)
            target_ = object.attr("value").cast<T>();
        else if constexpr (std::is_same_v<T, CefString>)
            target_ = object.cast<const CefPyString&>().string;
        else if constexpr (kIsCefRefPtr<T>)
            target_ = object.cast<const CefPyRefPtr&>().As<typename T::element_type>();
        else
            target_ = object.cast<const T&>();
    }

private:
    T& target_;
};

namespace pybind11::detail
{
    template <class T>
    struct type_caster<CefPyCType<T>>
    {
        PYBIND11_TYPE_CASTER(CefPyCType<T>, const_name("ctypes.") + ctypes_name<T>());

        bool
        load(handle source, bool)
        {
            Py_buffer view;

            if (!isinstance(source, CefPyCType<T>::Type()) || PyObject_GetBuffer(source.ptr(), &view, PyBUF_WRITABLE) != 0)
            {
                PyErr_Clear();
                return false;
            }

            // The ctypes object outlives the call, Python holds it as an argument.
            value.pointer = static_cast<T*>(view.buf);
            PyBuffer_Release(&view);
            return true;
        }
    };
}
