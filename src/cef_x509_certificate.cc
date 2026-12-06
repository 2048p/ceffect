// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_x509_certificate.h"

void
BindCefX509Certificate(py::module_& m)
{
    py::class_<
        CefX509CertPrincipal,
        CefRefPtr<CefX509CertPrincipal>>(m, "CefX509CertPrincipal")
        .def("GetDisplayName",           &CefX509CertPrincipal::GetDisplayName)
        .def("GetCommonName",            &CefX509CertPrincipal::GetCommonName)
        .def("GetLocalityName",          &CefX509CertPrincipal::GetLocalityName)
        .def("GetStateOrProvinceName",   &CefX509CertPrincipal::GetStateOrProvinceName)
        .def("GetCountryName",           &CefX509CertPrincipal::GetCountryName)
        .def("GetOrganizationNames",     CefPyWrap(&CefX509CertPrincipal::GetOrganizationNames))
        .def("GetOrganizationUnitNames", CefPyWrap(&CefX509CertPrincipal::GetOrganizationUnitNames));

    py::class_<
        CefX509Certificate,
        CefRefPtr<CefX509Certificate>> certificate(m, "CefX509Certificate");

    certificate
        .def("GetSubject",               &CefX509Certificate::GetSubject)
        .def("GetIssuer",                &CefX509Certificate::GetIssuer)
        .def("GetSerialNumber",          &CefX509Certificate::GetSerialNumber)
        .def("GetValidStart",            &CefX509Certificate::GetValidStart)
        .def("GetValidExpiry",           &CefX509Certificate::GetValidExpiry)
        .def("GetDEREncoded",            &CefX509Certificate::GetDEREncoded)
        .def("GetPEMEncoded",            &CefX509Certificate::GetPEMEncoded)
        .def("GetIssuerChainSize",       &CefX509Certificate::GetIssuerChainSize)
        .def("GetDEREncodedIssuerChain", CefPyWrap(&CefX509Certificate::GetDEREncodedIssuerChain))
        .def("GetPEMEncodedIssuerChain", CefPyWrap(&CefX509Certificate::GetPEMEncodedIssuerChain));

    certificate.attr("IssuerChainBinaryList") = py::module_::import("builtins")
        .attr("list")[m.attr("CefBinaryValue")];
}
