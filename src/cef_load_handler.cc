// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_load_handler.h"

class CefLoadHandlerPyToCpp : public CefPyToCppRefCounted<CefLoadHandler>
{
public:
    void
    OnLoadingStateChange(CefRefPtr<CefBrowser> browser,
                         bool                  isLoading,
                         bool                  canGoBack,
                         bool                  canGoForward) override
    {
        Override(
            "OnLoadingStateChange",
            browser,
            isLoading,
            canGoBack,
            canGoForward);
    }

    void
    OnLoadStart(CefRefPtr<CefBrowser> browser,
                CefRefPtr<CefFrame>   frame,
                TransitionType        transition_type) override
    {
        Override("OnLoadStart", browser, frame, transition_type);
    }

    void
    OnLoadEnd(CefRefPtr<CefBrowser> browser,
              CefRefPtr<CefFrame>   frame,
              int                   httpStatusCode) override
    {
        Override("OnLoadEnd", browser, frame, httpStatusCode);
    }

    void
    OnLoadError(CefRefPtr<CefBrowser> browser,
                CefRefPtr<CefFrame>   frame,
                ErrorCode             errorCode,
                const CefString&      errorText,
                const CefString&      failedUrl) override
    {
        Override(
            "OnLoadError",
            browser,
            frame,
            errorCode,
            errorText,
            failedUrl);
    }
};

void
BindCefLoadHandler(py::module_& m)
{
    py::class_<
        CefLoadHandler,
        CefLoadHandlerPyToCpp,
        CefRefPtr<CefLoadHandler>> handler(m, "CefLoadHandler");

    handler
        .def(py::init<>())
        .def("OnLoadingStateChange", &CefLoadHandler::OnLoadingStateChange)
        .def("OnLoadStart",          &CefLoadHandler::OnLoadStart)
        .def("OnLoadEnd",            &CefLoadHandler::OnLoadEnd)
        .def("OnLoadError",          &CefLoadHandler::OnLoadError);

    handler.attr("ErrorCode")      = m.attr("cef_errorcode_t");
    handler.attr("TransitionType") = m.attr("cef_transition_type_t");
}
