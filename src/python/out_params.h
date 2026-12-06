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

namespace py = pybind11;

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
    static py::handle
    Type()
    {
        PYBIND11_CONSTINIT static py::gil_safe_call_once_and_store<py::object> storage;

        return storage
            .call_once_and_store_result([]() -> py::object
            {
                return py::module_::import("ctypes").attr(py::detail::ctypes_name<T>().text);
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

struct CefPyString
{
    CefPyString() = default;

    explicit CefPyString(const CefString& value) : string(value)
    {
    }

    CefString string;
};

class CefPyRefPtr
{
public:
    CefPyRefPtr() = default;

    explicit CefPyRefPtr(py::object value) : value_(std::move(value))
    {
    }

    py::object
    Get() const
    {
        return value_ ? value_ : py::none();
    }

    void
    Set(py::handle value)
    {
        value_ = py::reinterpret_borrow<py::object>(value);
    }

    template <class T>
    CefRefPtr<T>
    As() const
    {
        py::object value = Get();
        return value.is_none() ? nullptr : value.cast<CefRefPtr<T>>();
    }

private:
    py::object value_;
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

    py::object
    ToPython() const
    {
        if constexpr (std::is_arithmetic_v<T>)
            return CefPyCType<T>::Type()(target_);
        else if constexpr (std::is_same_v<T, CefString>)
            return py::cast(CefPyString(target_));
        else if constexpr (kIsCefRefPtr<T>)
            return py::cast(CefPyRefPtr(py::cast(target_)));
        else
            return py::cast(target_, py::return_value_policy::copy);
    }

    void
    Finish(py::handle object) const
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

        static handle
        Type()
        {
            PYBIND11_CONSTINIT static gil_safe_call_once_and_store<object> storage;

            return storage
                .call_once_and_store_result([]() -> object { return module_::import("ctypes").attr(ctypes_name<T>().text); })
                .get_stored();
        }

        bool
        load(handle source, bool)
        {
            Py_buffer view;

            if (!isinstance(source, Type()) || PyObject_GetBuffer(source.ptr(), &view, PyBUF_WRITABLE) != 0)
            {
                PyErr_Clear();
                return false;
            }

            value.pointer = static_cast<T*>(view.buf);
            PyBuffer_Release(&view);
            return true;
        }

        static handle
        cast(CefPyCType<T> source, return_value_policy, handle)
        {
            return Type().attr("from_address")(reinterpret_cast<std::uintptr_t>(source.pointer)).release();
        }
    };
}
