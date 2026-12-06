// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <type_traits>
#include <utility>

#include "include/cef_base.h"
#include "python/type_casters.h"

// A CEF struct, with its C members as the C++ types CEF wraps them in.
template <class T, class... Options>
class CefPyClass : public pybind11::class_<T, Options...>
{
    using Base = pybind11::class_<T, Options...>;

public:
    using Base::Base;

    template <class... Args>
    CefPyClass&
    def(Args&&... args)
    {
        Base::def(std::forward<Args>(args)...);
        return *this;
    }

    template <class... Args>
    CefPyClass&
    def_readwrite(Args&&... args)
    {
        Base::def_readwrite(std::forward<Args>(args)...);
        return *this;
    }

    template <class... Args>
    CefPyClass&
    def_property(Args&&... args)
    {
        Base::def_property(std::forward<Args>(args)...);
        return *this;
    }

    template <class Struct>
    CefPyClass&
    def_string(const char* name, cef_string_t Struct::*field)
    {
        this->def_property(
            name,
            [field](const T& self) { return CefString(&(self.*field)); },
            [field](T& self, const CefString& value) { CefString(&(self.*field)) = value; }
        );
        return *this;
    }

    // Over the member itself, screen_info.rect.width = 10 changes the struct.
    template <class Wrapper, class Struct, class Field>
    CefPyClass&
    def_wrapped(const char* name, Field Struct::*field)
    {
        static_assert(std::is_base_of_v<Field, Wrapper> && sizeof(Wrapper) == sizeof(Field));

        this->def_property(
            name,
            pybind11::cpp_function([field](T& self) -> Wrapper& { return static_cast<Wrapper&>(self.*field); },
                                   pybind11::return_value_policy::reference_internal),
            [field](T& self, const Wrapper& value) { self.*field = value; }
        );
        return *this;
    }
};
