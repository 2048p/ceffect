// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <cstdint>

#include "include/cef_base.h"

namespace pybind11::detail
{
    // A window, cursor, event or display handle is its address, None is a null one.
    template <class T>
    struct cef_handle_caster
    {
        static constexpr auto name = const_name("int");

        template <class>
        using cast_op_type = T*&;

        bool
        load(handle source, bool convert)
        {
            if (source.is_none())
                return true;

            make_caster<std::uintptr_t> address;

            if (!address.load(source, convert))
                return false;

            value = reinterpret_cast<T*>(cast_op<std::uintptr_t>(address));
            return true;
        }

        static handle
        cast(const T* source, return_value_policy, handle)
        {
            return PyLong_FromVoidPtr(const_cast<T*>(source));
        }

        operator T*&()
        {
            return value;
        }

        T* value = nullptr;
    };
}

#if defined(OS_WIN)
#include "python/cefpy_handle_casters_win.h"
#elif defined(OS_LINUX)
#include "python/cefpy_handle_casters_linux.h"
#endif
