// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_box_layout.h"
#include "include/views/cef_view.h"

void
BindCefBoxLayout(py::module_& m)
{
    py::class_<CefBoxLayout, CefLayout, CefRefPtr<CefBoxLayout>>(m, "CefBoxLayout")
        .def("SetFlexForView",   &CefBoxLayout::SetFlexForView)
        .def("ClearFlexForView", &CefBoxLayout::ClearFlexForView);
}
