// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_auth_callback.h"

void
BindCefAuthCallback(py::module_& m)
{
    py::class_<CefAuthCallback, CefRefPtr<CefAuthCallback>>(m, "CefAuthCallback")
        .def("Continue", &CefAuthCallback::Continue)
        .def("Cancel",   &CefAuthCallback::Cancel);
}
