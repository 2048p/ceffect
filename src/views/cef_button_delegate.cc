// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "views/cef_button_delegate.h"

void
BindCefButtonDelegate(py::module_& m)
{
    py::class_<
        CefButtonDelegate,
        CefButtonDelegatePyToCpp<CefButtonDelegate>,
        CefViewDelegate,
        CefRefPtr<CefButtonDelegate>>(
        m, "CefButtonDelegate")
        .def(py::init<>())
        .def("OnButtonPressed",      &CefButtonDelegate::OnButtonPressed)
        .def("OnButtonStateChanged", &CefButtonDelegate::OnButtonStateChanged);
}
