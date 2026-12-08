// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_path_util.h"

void
BindCefPathUtil(py::module_& m)
{
    m.attr("PathKey") = m.attr("cef_path_key_t");

    m.def("CefGetPath", CefPyWrap(&CefGetPath));
}
