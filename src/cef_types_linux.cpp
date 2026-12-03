// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/internal/cef_types_linux.h"

void
BindCefTypesLinux(py::module_& m)
{
    // Xlib takes the Display* as a pointer, ctypes as its address.
    m.def("cef_get_xdisplay", [] { return reinterpret_cast<std::uintptr_t>(cef_get_xdisplay()); });
}
