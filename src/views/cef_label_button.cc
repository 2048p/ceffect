// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_label_button.h"
#include "include/views/cef_menu_button.h"

void
BindCefLabelButton(py::module_& m)
{
    py::class_<CefLabelButton, CefButton, CefRefPtr<CefLabelButton>>(m, "CefLabelButton")
        .def_static("CreateLabelButton", &CefLabelButton::CreateLabelButton)
        .def("AsMenuButton",             &CefLabelButton::AsMenuButton)
        .def("SetText",                  &CefLabelButton::SetText)
        .def("GetText",                  &CefLabelButton::GetText)
        .def("SetImage",                 &CefLabelButton::SetImage)
        .def("GetImage",                 &CefLabelButton::GetImage)
        .def("SetTextColor",             &CefLabelButton::SetTextColor)
        .def("SetEnabledTextColors",     &CefLabelButton::SetEnabledTextColors)
        .def("SetFontList",              &CefLabelButton::SetFontList)
        .def("SetHorizontalAlignment",   &CefLabelButton::SetHorizontalAlignment)
        .def("SetMinimumSize",           &CefLabelButton::SetMinimumSize)
        .def("SetMaximumSize",           &CefLabelButton::SetMaximumSize);
}
