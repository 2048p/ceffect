// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>
#include <pybind11/gil_safe_call_once.h>

#include <cstdint>
#include <type_traits>

#include "include/cef_base.h"
#include "python/type_casters.h"

namespace py = pybind11;

template <class T>
struct CefPyCType
{
    CefPyCType() = default;

    CefPyCType(T& value) : pointer(&value)
    {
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

    explicit CefPyString(CefString& target) : string(target.GetWritableStruct())
    {
    }

    operator CefString&()
    {
        return string;
    }

    CefString string;
};

class CefPyRefPtr
{
public:
    CefPyRefPtr() = default;

    template <class T>
    explicit CefPyRefPtr(CefRefPtr<T>& target) : target_(&target)
    {
        load_  = [](void* target) { return py::cast(*static_cast<CefRefPtr<T>*>(target)); };
        store_ = [](void* target, py::handle value)
        {
            *static_cast<CefRefPtr<T>*>(target) = value.is_none() ? nullptr : value.cast<CefRefPtr<T>>();
        };
    }

    py::object
    Get() const
    {
        if (target_)
            return load_(target_);

        return value_ ? value_ : py::none();
    }

    void
    Set(py::handle value)
    {
        if (target_)
            store_(target_, value);
        else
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
    void*      target_ = nullptr;
    py::object (*load_)(void*);
    void (*store_)(void*, py::handle);
};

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
