// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_unresponsive_process_callback.h"

void
BindCefUnresponsiveProcessCallback(py::module_& m)
{
    py::class_<
        CefUnresponsiveProcessCallback,
        CefRefPtr<CefUnresponsiveProcessCallback>>(
        m, "CefUnresponsiveProcessCallback")
        .def("Wait",      &CefUnresponsiveProcessCallback::Wait)
        .def("Terminate", &CefUnresponsiveProcessCallback::Terminate);
}
