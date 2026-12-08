// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_button.h"
#include "include/views/cef_label_button.h"

void
BindCefButton(py::module_& m)
{
    py::class_<CefButton, CefView, CefRefPtr<CefButton>>(m, "CefButton")
        .def("AsLabelButton",     &CefButton::AsLabelButton)
        .def("SetState",          &CefButton::SetState)
        .def("GetState",          &CefButton::GetState)
        .def("SetInkDropEnabled", &CefButton::SetInkDropEnabled)
        .def("SetTooltipText",    &CefButton::SetTooltipText)
        .def("SetAccessibleName", &CefButton::SetAccessibleName);
}
