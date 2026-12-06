// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_request_handler.h"

class CefRequestHandlerPyToCpp : public CefPyToCppRefCounted<CefRequestHandler>
{
public:
    bool
    OnBeforeBrowse(CefRefPtr<CefBrowser> browser,
                   CefRefPtr<CefFrame>   frame,
                   CefRefPtr<CefRequest> request,
                   bool                  user_gesture,
                   bool                  is_redirect) override
    {
        return Override<bool>(
            "OnBeforeBrowse",
            browser,
            frame,
            request,
            user_gesture,
            is_redirect)
            .value_or(false);
    }

    bool
    OnOpenURLFromTab(CefRefPtr<CefBrowser> browser,
                     CefRefPtr<CefFrame>   frame,
                     const CefString&      target_url,
                     WindowOpenDisposition target_disposition,
                     bool                  user_gesture) override
    {
        return Override<bool>(
            "OnOpenURLFromTab",
            browser,
            frame,
            target_url,
            target_disposition,
            user_gesture)
            .value_or(false);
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

    bool
    GetAuthCredentials(CefRefPtr<CefBrowser>      browser,
                       const CefString&           origin_url,
                       bool                       isProxy,
                       const CefString&           host,
                       int                        port,
                       const CefString&           realm,
                       const CefString&           scheme,
                       CefRefPtr<CefAuthCallback> callback) override
    {
        return Override<bool>(
            "GetAuthCredentials",
            browser,
            origin_url,
            isProxy,
            host,
            port,
            realm,
            scheme,
            callback)
            .value_or(false);
    }

    bool
    OnCertificateError(CefRefPtr<CefBrowser>  browser,
                       cef_errorcode_t        cert_error,
                       const CefString&       request_url,
                       CefRefPtr<CefSSLInfo>  ssl_info,
                       CefRefPtr<CefCallback> callback) override
    {
        return Override<bool>(
            "OnCertificateError",
            browser,
            cert_error,
            request_url,
            ssl_info,
            callback)
            .value_or(false);
    }

    bool
    OnSelectClientCertificate(CefRefPtr<CefBrowser>                         browser,
                              bool                                          isProxy,
                              const CefString&                              host,
                              int                                           port,
                              const X509CertificateList&                    certificates,
                              CefRefPtr<CefSelectClientCertificateCallback> callback) override
    {
        return Override<bool>(
            "OnSelectClientCertificate",
            browser,
            isProxy,
            host,
            port,
            certificates,
            callback)
            .value_or(false);
    }

    void
    OnRenderViewReady(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnRenderViewReady", browser);
    }

    bool
    OnRenderProcessUnresponsive(CefRefPtr<CefBrowser>                     browser,
                                CefRefPtr<CefUnresponsiveProcessCallback> callback) override
    {
        return Override<bool>(
            "OnRenderProcessUnresponsive",
            browser,
            callback)
            .value_or(false);
    }

    void
    OnRenderProcessResponsive(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnRenderProcessResponsive", browser);
    }

    void
    OnRenderProcessTerminated(CefRefPtr<CefBrowser> browser,
                              TerminationStatus     status,
                              int                   error_code,
                              const CefString&      error_string) override
    {
        Override(
            "OnRenderProcessTerminated",
            browser,
            status,
            error_code,
            error_string);
    }

    void
    OnDocumentAvailableInMainFrame(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnDocumentAvailableInMainFrame", browser);
    }
};

void
BindCefRequestHandler(py::module_& m)
{
    py::class_<
        CefSelectClientCertificateCallback,
        CefRefPtr<CefSelectClientCertificateCallback>>(
        m, "CefSelectClientCertificateCallback")
        .def("Select", &CefSelectClientCertificateCallback::Select);

    py::class_<
        CefRequestHandler,
        CefRequestHandlerPyToCpp,
        CefRefPtr<CefRequestHandler>> handler(m, "CefRequestHandler");

    handler
        .def(py::init<>())
        .def("OnBeforeBrowse",                 &CefRequestHandler::OnBeforeBrowse)
        .def("OnOpenURLFromTab",               &CefRequestHandler::OnOpenURLFromTab)
        .def("GetResourceRequestHandler",      CefPyWrap(&CefRequestHandler::GetResourceRequestHandler))
        .def("GetAuthCredentials",             &CefRequestHandler::GetAuthCredentials)
        .def("OnCertificateError",             &CefRequestHandler::OnCertificateError)
        .def("OnSelectClientCertificate",      &CefRequestHandler::OnSelectClientCertificate)
        .def("OnRenderViewReady",              &CefRequestHandler::OnRenderViewReady)
        .def("OnRenderProcessUnresponsive",    &CefRequestHandler::OnRenderProcessUnresponsive)
        .def("OnRenderProcessResponsive",      &CefRequestHandler::OnRenderProcessResponsive)
        .def("OnRenderProcessTerminated",      &CefRequestHandler::OnRenderProcessTerminated)
        .def("OnDocumentAvailableInMainFrame", &CefRequestHandler::OnDocumentAvailableInMainFrame);

    handler.attr("TerminationStatus")     = m.attr("cef_termination_status_t");
    handler.attr("WindowOpenDisposition") = m.attr("cef_window_open_disposition_t");
    handler.attr("X509CertificateList")   = py::module_::import("builtins")
        .attr("list")[m.attr("CefX509Certificate")];
}
