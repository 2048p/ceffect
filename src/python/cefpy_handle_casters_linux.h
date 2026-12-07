// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include "python/cefpy_handle_casters.h"

namespace pybind11::detail
{
    template <>
    struct type_caster<XEvent> : cef_handle_caster<XEvent>
    {
    };

    template <>
    struct type_caster<XDisplay> : cef_handle_caster<XDisplay>
    {
    };
}
