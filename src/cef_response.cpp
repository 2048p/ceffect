// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_response.h"

void
BindCefResponse(py::module_& m)
{
    py::class_<CefResponse, CefRefPtr<CefResponse>> response(m, "CefResponse");

    response
        .def_static("Create",    &CefResponse::Create)
        .def("IsReadOnly",       &CefResponse::IsReadOnly)
        .def("GetError",         &CefResponse::GetError)
        .def("SetError",         &CefResponse::SetError)
        .def("GetStatus",        &CefResponse::GetStatus)
        .def("SetStatus",        &CefResponse::SetStatus)
        .def("GetStatusText",    &CefResponse::GetStatusText)
        .def("SetStatusText",    &CefResponse::SetStatusText)
        .def("GetMimeType",      &CefResponse::GetMimeType)
        .def("SetMimeType",      &CefResponse::SetMimeType)
        .def("GetCharset",       &CefResponse::GetCharset)
        .def("SetCharset",       &CefResponse::SetCharset)
        .def("GetHeaderByName",  &CefResponse::GetHeaderByName)
        .def("SetHeaderByName",  &CefResponse::SetHeaderByName)
        .def("GetHeaderMap",     ByReference(&CefResponse::GetHeaderMap))
        .def("SetHeaderMap",     &CefResponse::SetHeaderMap)
        .def("GetURL",           &CefResponse::GetURL)
        .def("SetURL",           &CefResponse::SetURL);

    response.attr("HeaderMap") = m.attr("CefRequest").attr("HeaderMap");
}
