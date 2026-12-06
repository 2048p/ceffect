// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_ssl_status.h"

void
BindCefSSLStatus(py::module_& m)
{
    py::class_<CefSSLStatus, CefRefPtr<CefSSLStatus>>(m, "CefSSLStatus")
        .def("IsSecureConnection", &CefSSLStatus::IsSecureConnection)
        .def("GetCertStatus",      &CefSSLStatus::GetCertStatus)
        .def("GetSSLVersion",      &CefSSLStatus::GetSSLVersion)
        .def("GetContentStatus",   &CefSSLStatus::GetContentStatus)
        .def("GetX509Certificate", &CefSSLStatus::GetX509Certificate);
}
