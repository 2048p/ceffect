// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/internal/cef_time_wrappers.h"

void
BindCefTimeWrappers(py::module_& m)
{
    py::class_<CefBaseTime>(m, "CefBaseTime")
        .def(py::init<>())
        .def_readwrite("val", &CefBaseTime::val)
        .def_static("Now",    &CefBaseTime::Now);
}
