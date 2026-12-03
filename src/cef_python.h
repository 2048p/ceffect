// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>
#include <pybind11/gil_safe_call_once.h>
#include <pybind11/native_enum.h>
#include <pybind11/stl.h>

#include <atomic>
#include <cstdint>
#include <map>
#include <optional>
#include <string>
#include <type_traits>
#include <utility>

#include "include/cef_base.h"

namespace py = pybind11;

PYBIND11_DECLARE_HOLDER_TYPE(T, CefRefPtr<T>, true);

// A bool&, int&... CEF hands out to be written is the ctypes object of that type
// over the same memory, Python writes its .value where C++ writes the variable.
template <class T>
struct CType
{
    CType() = default;

    CType(T& value) : pointer(&value)
    {
    }

    operator T&() const
    {
        return *pointer;
    }

    T* pointer = nullptr;
};

template <class T>
constexpr auto
CTypeName()
{
    using py::detail::const_name;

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

// Python strings can't be changed, so where CEF hands out a CefString& to be
// written Python gets CEF's string class, attached to that same string.
struct PyCefString
{
    PyCefString() = default;

    explicit PyCefString(CefString& target) : string(target.GetWritableStruct())
    {
    }

    CefString string;
};

namespace pybind11::detail
{
    template <class T>
    struct type_caster<CType<T>>
    {
        PYBIND11_TYPE_CASTER(CType<T>, const_name("ctypes.") + CTypeName<T>());

        static handle
        Type()
        {
            PYBIND11_CONSTINIT static gil_safe_call_once_and_store<object> storage;

            return storage
                .call_once_and_store_result([] { return module_::import("ctypes").attr(CTypeName<T>().text); })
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
        cast(CType<T> source, return_value_policy, handle)
        {
            return Type().attr("from_address")(reinterpret_cast<std::uintptr_t>(source.pointer)).release();
        }
    };

    // CEF's header maps can repeat a name, a list of (name, value) pairs keeps them.
    template <class Key, class Value, class Compare, class Alloc>
    struct type_caster<std::multimap<Key, Value, Compare, Alloc>>
    {
        using Map  = std::multimap<Key, Value, Compare, Alloc>;
        using Pair = std::pair<Key, Value>;

        PYBIND11_TYPE_CASTER(Map, const_name("list[") + make_caster<Pair>::name + const_name("]"));

        bool
        load(handle source, bool convert)
        {
            if (!isinstance<sequence>(source) || isinstance<str>(source))
                return false;

            value.clear();

            for (handle item : reinterpret_borrow<sequence>(source))
            {
                make_caster<Pair> pair;

                if (!pair.load(item, convert))
                    return false;

                value.insert(cast_op<Pair&&>(std::move(pair)));
            }

            return true;
        }

        template <class Source>
        static handle
        cast(Source&& source, return_value_policy policy, handle parent)
        {
            list result;

            for (const auto& pair : source)
                result.append(reinterpret_steal<object>(make_caster<Pair>::cast(pair, policy, parent)));

            return result.release();
        }
    };

    template <class T>
    struct polymorphic_type_hook<T, enable_if_t<std::is_base_of_v<CefBaseRefCounted, T> || std::is_base_of_v<CefBaseScoped, T>>>
    {
        static const void*
        get(const T* source, const std::type_info*&)
        {
            return source;
        }
    };

    template <>
    struct type_caster<CefString>
    {
        PYBIND11_TYPE_CASTER(CefString, const_name("str"));

        bool
        load(handle source, bool)
        {
            Py_ssize_t length;
            wchar_t*   data = PyUnicode_AsWideCharString(source.ptr(), &length);

            if (!data)
            {
                PyErr_Clear();
                return false;
            }

            value.FromWString(data, length);
            PyMem_Free(data);
            return true;
        }

        static handle
        cast(const CefString& source, return_value_policy, handle)
        {
            return PyUnicode_FromWideChar(reinterpret_cast<const wchar_t*>(source.c_str()), source.length());
        }
    };
}

template <class T>
class PyRefCounted : public T
{
public:
    void
    AddRef() const override
    {
        if (count_.fetch_add(1, std::memory_order_relaxed) == 1)
            KeepAlive();
    }

    bool
    Release() const override
    {
        int count = count_.fetch_sub(1, std::memory_order_acq_rel);

        if (count == 1)
        {
            delete this;
            return true;
        }

        if (count == 2)
            KeepAlive();

        return false;
    }

    bool
    HasOneRef() const override
    {
        return count_.load(std::memory_order_acquire) == 1;
    }

    bool
    HasAtLeastOneRef() const override
    {
        return count_.load(std::memory_order_acquire) >= 1;
    }

protected:
    // Nothing comes back when Python doesn't override the method or it raised, so
    // the caller falls back to CEF's own implementation.
    template <class Return = void, class... Args>
    std::conditional_t<std::is_void_v<Return>, void, std::optional<Return>>
    Override(const char* name, Args&&... args) const
    {
        py::gil_scoped_acquire gil;

        if (py::function override = py::get_override(static_cast<const T*>(this), name))
        {
            try
            {
                if constexpr (std::is_void_v<Return>)
                    override(std::forward<Args>(args)...);
                else
                    return override(std::forward<Args>(args)...).template cast<Return>();
            }
            catch (py::error_already_set& error)
            {
                error.discard_as_unraisable(name);
            }
            catch (const std::exception& error)
            {
                PyErr_SetString(PyExc_RuntimeError, error.what());
                PyErr_WriteUnraisable(py::str(name).ptr());
            }
        }

        if constexpr (!std::is_void_v<Return>)
            return std::nullopt;
    }

private:
    void
    KeepAlive() const
    {
        py::gil_scoped_acquire gil;

        bool held = count_.load(std::memory_order_acquire) > 1;

        if (held && !self_)
            self_ = py::cast(static_cast<const T*>(this)).release().ptr();
        else if (!held && self_)
            Py_DECREF(std::exchange(self_, nullptr));
    }

    mutable std::atomic<int> count_ = 0;
    mutable PyObject*        self_  = nullptr;
};

template <class T, class... Options>
class CefClass : public py::class_<T, Options...>
{
    using Base = py::class_<T, Options...>;

public:
    using Base::Base;

    template <class... Args>
    CefClass&
    def(Args&&... args)
    {
        Base::def(std::forward<Args>(args)...);
        return *this;
    }

    template <class... Args>
    CefClass&
    def_readwrite(Args&&... args)
    {
        Base::def_readwrite(std::forward<Args>(args)...);
        return *this;
    }

    template <class... Args>
    CefClass&
    def_property(Args&&... args)
    {
        Base::def_property(std::forward<Args>(args)...);
        return *this;
    }

    template <class Struct>
    CefClass&
    def_string(const char* name, cef_string_t Struct::*field)
    {
        this->def_property(
            name,
            [field](const T& self) { return CefString(&(self.*field)); },
            [field](T& self, const CefString& value) { CefString(&(self.*field)) = value; }
        );
        return *this;
    }

    template <class Struct, class Handle>
    CefClass&
    def_handle(const char* name, Handle Struct::*field)
    {
        this->def_property(
            name,
            [field](const T& self) { return reinterpret_cast<std::uintptr_t>(self.*field); },
            [field](T& self, std::uintptr_t value) { self.*field = reinterpret_cast<Handle>(value); }
        );
        return *this;
    }
};

template <class T>
constexpr bool is_multimap = false;

template <class... T>
constexpr bool is_multimap<std::multimap<T...>> = true;

// A std::vector, std::map or std::multimap taken by reference is a Python list or
// dict passed in, CEF reads it and refills it in place.
template <class Class, class Value>
auto
ByReference(void (Class::*method)(Value&))
{
    constexpr bool map = requires { typename Value::mapped_type; } && !is_multimap<Value>;

    return [method](Class& self, std::conditional_t<map, py::dict, py::list> container)
    {
        Value value = container.template cast<Value>();
        (self.*method)(value);
        container.attr("clear")();
        container.attr(map ? "update" : "extend")(value);
    };
}

template <class Handle>
Handle
ToHandle(std::optional<std::uintptr_t> value)
{
    return reinterpret_cast<Handle>(value.value_or(0));
}

template <class Handle>
std::uintptr_t
FromHandle(Handle handle)
{
    return reinterpret_cast<std::uintptr_t>(handle);
}
