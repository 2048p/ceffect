// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_media_router.h"
#include "include/cef_request_context.h"
#include "include/cef_request_context_handler.h"

void
BindCefRequestContext(py::module_& m)
{
    using Settings = const CefRequestContextSettings&;
    using Other    = CefRefPtr<CefRequestContext>;
    using Handler  = CefRefPtr<CefRequestContextHandler>;

    py::class_<
        CefRequestContext,
        CefPreferenceManager,
        CefRefPtr<CefRequestContext>>(m, "CefRequestContext")
        .def_static("GetGlobalContext", &CefRequestContext::GetGlobalContext)
        .def_static("CreateContext",    py::overload_cast<Settings, Handler>(&CefRequestContext::CreateContext))
        .def_static("CreateContext",    py::overload_cast<Other, Handler>(&CefRequestContext::CreateContext))
        .def("GetCookieManager",        &CefRequestContext::GetCookieManager)
        .def("GetMediaRouter",          &CefRequestContext::GetMediaRouter);
}
