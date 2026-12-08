// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_menu_button.h"

void
BindCefMenuButton(py::module_& m)
{
    py::class_<CefMenuButton, CefLabelButton, CefRefPtr<CefMenuButton>>(m, "CefMenuButton")
        .def_static("CreateMenuButton", &CefMenuButton::CreateMenuButton)
        .def("ShowMenu",                &CefMenuButton::ShowMenu)
        .def("TriggerMenu",             &CefMenuButton::TriggerMenu);
}
