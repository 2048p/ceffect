// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_stream_resource_handler.h"

void
BindCefStreamResourceHandler(py::module_& m)
{
    py::class_<
        CefStreamResourceHandler,
        CefResourceHandler,
        CefRefPtr<CefStreamResourceHandler>>(m, "CefStreamResourceHandler")
        .def(py::init<const CefString&, CefRefPtr<CefStreamReader>>())
        .def(py::init<
             int,
             const CefString&,
             const CefString&,
             CefResponse::HeaderMap,
             CefRefPtr<CefStreamReader>>());
}
