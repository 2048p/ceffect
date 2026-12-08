// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_box_layout.h"
#include "include/views/cef_fill_layout.h"

void
BindCefLayout(py::module_& m)
{
    py::class_<CefLayout, CefRefPtr<CefLayout>>(m, "CefLayout")
        .def("AsBoxLayout",  &CefLayout::AsBoxLayout)
        .def("AsFillLayout", &CefLayout::AsFillLayout)
        .def("IsValid",      &CefLayout::IsValid);
}
