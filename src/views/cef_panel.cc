// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/views/cef_panel.h"
#include "include/views/cef_window.h"

void
BindCefPanel(py::module_& m)
{
    py::class_<CefPanel, CefView, CefRefPtr<CefPanel>>(m, "CefPanel")
        .def_static("CreatePanel",  &CefPanel::CreatePanel)
        .def("AsWindow",            &CefPanel::AsWindow)
        .def("Layout",              &CefPanel::Layout)
        .def("AddChildView",        &CefPanel::AddChildView)
        .def("AddChildViewAt",      &CefPanel::AddChildViewAt)
        .def("ReorderChildView",    &CefPanel::ReorderChildView)
        .def("RemoveChildView",     &CefPanel::RemoveChildView)
        .def("RemoveAllChildViews", &CefPanel::RemoveAllChildViews)
        .def("GetChildViewCount",   &CefPanel::GetChildViewCount)
        .def("GetChildViewAt",      &CefPanel::GetChildViewAt);
}
