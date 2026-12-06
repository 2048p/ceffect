// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_ssl_info.h"

void
BindCefSSLInfo(py::module_& m)
{
    py::class_<CefSSLInfo, CefRefPtr<CefSSLInfo>>(m, "CefSSLInfo")
        .def("GetCertStatus",      &CefSSLInfo::GetCertStatus)
        .def("GetX509Certificate", &CefSSLInfo::GetX509Certificate);

    m.def("CefIsCertStatusError", &CefIsCertStatusError);
}
