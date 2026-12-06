// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "views/cef_view_delegate.h"

#include "include/views/cef_panel_delegate.h"

void
BindCefPanelDelegate(py::module_& m)
{
    py::class_<
        CefPanelDelegate,
        CefViewDelegatePyToCpp<CefPanelDelegate>,
        CefViewDelegate,
        CefRefPtr<CefPanelDelegate>>(
        m, "CefPanelDelegate")
        .def(py::init<>());
}
