// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <map>
#include <memory>
#include <type_traits>
#include <utility>

#include "include/base/cef_bind.h"
#include "include/base/cef_callback.h"
#include "include/cef_base.h"
#include "python/call.h"

PYBIND11_DECLARE_HOLDER_TYPE(T, CefRefPtr<T>, true);

namespace pybind11
{
    // No RTTI lookup, CEF hands every object out as the type it declares.
    template <class T>
    struct polymorphic_type_hook<T, detail::enable_if_t<std::is_polymorphic_v<T>>>
    {
        static const void*
        get(const T* source, const std::type_info*&)
        {
            return source;
        }
    };
}

namespace pybind11::detail
{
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
            int order = -1;
            return PyUnicode_DecodeUTF16(
                reinterpret_cast<const char*>(source.c_str()),
                source.length() * 2,
                "surrogatepass",
                &order);
        }
    };

    template <class Return, class... Args>
    struct type_caster<::base::RepeatingCallback<Return(Args...)>>
    {
        using Callback = ::base::RepeatingCallback<Return(Args...)>;

        PYBIND11_TYPE_CASTER(
            Callback,
            const_name("Callable[[") +
                concat(make_caster<Args>::name...) +
                const_name("], ") +
                make_caster<Return>::name +
                const_name("]"));

        bool
        load(handle source, bool)
        {
            if (source.is_none())
            {
                value = Callback();
                return true;
            }

            if (!PyCallable_Check(source.ptr()))
                return false;

            // CEF destroys callbacks on any thread.
            std::shared_ptr<object> function(
                new object(reinterpret_borrow<object>(source)),
                [](object* function)
                {
                    gil_scoped_acquire gil;
                    delete function;
                });

            value = ::base::BindRepeating(
                [](const std::shared_ptr<object>& function, Args... args) -> Return
                {
                    gil_scoped_acquire gil;

                    if constexpr (std::is_void_v<Return>)
                        CefPyCall(*function, "callback", std::forward<Args>(args)...);
                    else
                        return CefPyCall<Return>(
                            *function,
                            "callback",
                            std::forward<Args>(args)...)
                            .value_or(Return());
                },
                std::move(function));

            return true;
        }

        static handle
        cast(const Callback& source, return_value_policy, handle)
        {
            if (source.is_null())
                return none().release();

            return cpp_function(
                [source](Args... args) -> Return
                {
                    return source.Run(std::forward<Args>(args)...);
                })
                .release();
        }
    };

    // Header maps repeat names, a dict would drop them.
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
                result.append(reinterpret_steal<object>(
                    make_caster<Pair>::cast(pair, policy, parent)));

            return result.release();
        }
    };
}
