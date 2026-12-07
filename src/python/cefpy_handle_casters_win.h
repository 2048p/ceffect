// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include "python/cefpy_handle_casters.h"

namespace pybind11::detail
{
    template <>
    struct type_caster<HWND__> : cef_handle_caster<HWND__>
    {
    };

    template <>
    struct type_caster<HICON__> : cef_handle_caster<HICON__>
    {
    };

    template <>
    struct type_caster<HINSTANCE__> : cef_handle_caster<HINSTANCE__>
    {
    };

    template <>
    struct type_caster<HMENU__> : cef_handle_caster<HMENU__>
    {
    };

    template <>
    struct type_caster<MSG> : cef_handle_caster<MSG>
    {
    };
}
