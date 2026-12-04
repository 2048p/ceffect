// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/views/cef_browser_view.h"
#include "include/views/cef_display.h"
#include "include/views/cef_window.h"

void
BindCefWindow(py::module_& m)
{
    py::class_<CefWindow, CefPanel, CefRefPtr<CefWindow>>(m, "CefWindow")
        .def("RemoveAllAccelerators",         &CefWindow::RemoveAllAccelerators)
        .def("SetThemeColor",                 &CefWindow::SetThemeColor)
        .def("ThemeChanged",                  &CefWindow::ThemeChanged)
        .def("GetRuntimeStyle",               &CefWindow::GetRuntimeStyle);
}
