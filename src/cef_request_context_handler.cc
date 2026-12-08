// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_request_context_handler.h"

class CefRequestContextHandlerPyToCpp : public CefPyToCppRefCounted<CefRequestContextHandler>
{
public:
    void
    OnRequestContextInitialized(CefRefPtr<CefRequestContext> request_context) override
    {
        Override("OnRequestContextInitialized", request_context);
    }

    CefRefPtr<CefResourceRequestHandler>
    GetResourceRequestHandler(CefRefPtr<CefBrowser> browser,
                              CefRefPtr<CefFrame>   frame,
                              CefRefPtr<CefRequest> request,
                              bool                  is_navigation,
                              bool                  is_download,
                              const CefString&      request_initiator,
                              bool&                 disable_default_handling) override
    {
        return Override<CefRefPtr<CefResourceRequestHandler>>(
            "GetResourceRequestHandler",
            browser,
            frame,
            request,
            is_navigation,
            is_download,
            request_initiator,
            CefPyOut(disable_default_handling))
            .value_or(nullptr);
    }
};

void
BindCefRequestContextHandler(py::module_& m)
{
    py::class_<
        CefRequestContextHandler,
        CefRequestContextHandlerPyToCpp,
        CefRefPtr<CefRequestContextHandler>>(m, "CefRequestContextHandler")
        .def(py::init<>())
        .def("OnRequestContextInitialized", &CefRequestContextHandler::OnRequestContextInitialized)
        .def("GetResourceRequestHandler",   CefPyWrap(&CefRequestContextHandler::GetResourceRequestHandler));
}
