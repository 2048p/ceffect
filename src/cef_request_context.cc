// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_request_context.h"

void
BindCefRequestContext(py::module_& m)
{
    py::class_<CefRequestContext, CefPreferenceManager, CefRefPtr<CefRequestContext>>(m, "CefRequestContext")
        .def_static("GetGlobalContext", &CefRequestContext::GetGlobalContext)
        .def("GetCookieManager",        &CefRequestContext::GetCookieManager);
}
