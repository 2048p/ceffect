// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_registration.h"

void
BindCefRegistration(py::module_& m)
{
    py::class_<CefRegistration, CefRefPtr<CefRegistration>>(m, "CefRegistration");
}
