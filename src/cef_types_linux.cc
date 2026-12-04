// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/internal/cef_types_linux.h"

void
BindCefTypesLinux(py::module_& m)
{
    m.def("cef_get_xdisplay", &cef_get_xdisplay);
}
