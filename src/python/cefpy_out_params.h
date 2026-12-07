// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/gil_safe_call_once.h>
#include <pybind11/pybind11.h>

#include <cstdint>
#include <type_traits>

#include "include/cef_base.h"
#include "python/cefpy_type_casters.h"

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
    // Looked up once, every out-parameter of type T uses it.
    static pybind11::handle
    Type()
    {
        PYBIND11_CONSTINIT static pybind11::gil_safe_call_once_and_store<pybind11::object> ctypes_type;

        return ctypes_type
            .call_once_and_store_result(
                []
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
    operator CefString&()
    {
        return string;
    }

    CefString string;
};

// A CefRefPtr<T>& out-parameter, Python sets |value| and CEF gets it back.
struct CefPyRefPtr
{
    template <class T>
    CefRefPtr<T>
    As() const
    {
        if (value.is_none())
            return nullptr;

        return value.cast<CefRefPtr<T>>();
    }

    pybind11::object value = pybind11::none();
};

template <class T>
constexpr bool kIsCefRefPtr = false;

template <class T>
constexpr bool kIsCefRefPtr<CefRefPtr<T>> = true;

// A T& CEF passes to Python. Python gets a copy of its own, written to
// CEF's when the call returns.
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
            return pybind11::cast(CefPyString{target_});
        else if constexpr (kIsCefRefPtr<T>)
            return pybind11::cast(CefPyRefPtr{pybind11::cast(target_)});
        else
            return pybind11::cast(target_, pybind11::return_value_policy::copy);
    }

    void
    Finish(pybind11::handle out_object) const
    {
        if constexpr (std::is_arithmetic_v<T>)
            target_ = out_object.attr("value").cast<T>();
        else if constexpr (std::is_same_v<T, CefString>)
            target_ = out_object.cast<const CefPyString&>().string;
        else if constexpr (kIsCefRefPtr<T>)
            target_ = out_object.cast<const CefPyRefPtr&>().As<typename T::element_type>();
        else
            target_ = out_object.cast<const T&>();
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
            Py_buffer ctypes_buffer;

            if (!isinstance(source, CefPyCType<T>::Type()))
            {
                PyErr_Clear();
                return false;
            }

            if (PyObject_GetBuffer(
                    source.ptr(),
                    &ctypes_buffer,
                    PyBUF_WRITABLE) != 0)
            {
                PyErr_Clear();
                return false;
            }

            // The ctypes object outlives the call, Python holds it as an argument.
            value.pointer = static_cast<T*>(ctypes_buffer.buf);
            PyBuffer_Release(&ctypes_buffer);

            return true;
        }
    };
}
