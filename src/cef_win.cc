// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/internal/cef_win.h"

void
BindCefWin(py::module_& m)
{
    CefPyClass<CefMainArgs>(m, "CefMainArgs")
        .def(py::init<>())
        .def(py::init<HINSTANCE>())
        .def_readwrite("instance", &CefMainArgs::instance);

    CefPyClass<CefWindowInfo>(m, "CefWindowInfo")
        .def(py::init<>())
        .def_readwrite       ("ex_style",                     &CefWindowInfo::ex_style)
        .def_string          ("window_name",                  &CefWindowInfo::window_name)
        .def_readwrite       ("style",                        &CefWindowInfo::style)
        .def_wrapped<CefRect>("bounds",                       &CefWindowInfo::bounds)
        .def_readwrite       ("parent_window",                &CefWindowInfo::parent_window)
        .def_readwrite       ("menu",                         &CefWindowInfo::menu)
        .def_readwrite       ("windowless_rendering_enabled", &CefWindowInfo::windowless_rendering_enabled)
        .def_readwrite       ("shared_texture_enabled",       &CefWindowInfo::shared_texture_enabled)
        .def_readwrite       ("external_begin_frame_enabled", &CefWindowInfo::external_begin_frame_enabled)
        .def_readwrite       ("window",                       &CefWindowInfo::window)
        .def_readwrite       ("runtime_style",                &CefWindowInfo::runtime_style)
        .def("SetAsChild",                                    &CefWindowInfo::SetAsChild)
        .def("SetAsPopup",                                    &CefWindowInfo::SetAsPopup)
        .def("SetAsWindowless",                               &CefWindowInfo::SetAsWindowless);

    m.def("CefSetOSModalLoop", &CefSetOSModalLoop);
}
