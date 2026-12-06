// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_resource_request_handler.h"

class CefResourceRequestHandlerPyToCpp : public CefPyToCppRefCounted<CefResourceRequestHandler>
{
public:
    CefRefPtr<CefCookieAccessFilter>
    GetCookieAccessFilter(CefRefPtr<CefBrowser> browser,
                          CefRefPtr<CefFrame>   frame,
                          CefRefPtr<CefRequest> request) override
    {
        return Override<CefRefPtr<CefCookieAccessFilter>>(
            "GetCookieAccessFilter",
            browser,
            frame,
            request)
            .value_or(nullptr);
    }

    ReturnValue
    OnBeforeResourceLoad(CefRefPtr<CefBrowser>  browser,
                         CefRefPtr<CefFrame>    frame,
                         CefRefPtr<CefRequest>  request,
                         CefRefPtr<CefCallback> callback) override
    {
        return Override<ReturnValue>(
            "OnBeforeResourceLoad",
            browser,
            frame,
            request,
            callback)
            .value_or(RV_CONTINUE);
    }

    CefRefPtr<CefResourceHandler>
    GetResourceHandler(CefRefPtr<CefBrowser> browser,
                       CefRefPtr<CefFrame>   frame,
                       CefRefPtr<CefRequest> request) override
    {
        return Override<CefRefPtr<CefResourceHandler>>(
            "GetResourceHandler",
            browser,
            frame,
            request)
            .value_or(nullptr);
    }

    void
    OnResourceRedirect(CefRefPtr<CefBrowser>  browser,
                       CefRefPtr<CefFrame>    frame,
                       CefRefPtr<CefRequest>  request,
                       CefRefPtr<CefResponse> response,
                       CefString&             new_url) override
    {
        Override(
            "OnResourceRedirect",
            browser,
            frame,
            request,
            response,
            CefPyOut(new_url));
    }

    bool
    OnResourceResponse(CefRefPtr<CefBrowser>  browser,
                       CefRefPtr<CefFrame>    frame,
                       CefRefPtr<CefRequest>  request,
                       CefRefPtr<CefResponse> response) override
    {
        return Override<bool>(
            "OnResourceResponse",
            browser,
            frame,
            request,
            response)
            .value_or(false);
    }

    CefRefPtr<CefResponseFilter>
    GetResourceResponseFilter(CefRefPtr<CefBrowser>  browser,
                              CefRefPtr<CefFrame>    frame,
                              CefRefPtr<CefRequest>  request,
                              CefRefPtr<CefResponse> response) override
    {
        return Override<CefRefPtr<CefResponseFilter>>(
            "GetResourceResponseFilter",
            browser,
            frame,
            request,
            response)
            .value_or(nullptr);
    }

    void
    OnResourceLoadComplete(CefRefPtr<CefBrowser>  browser,
                           CefRefPtr<CefFrame>    frame,
                           CefRefPtr<CefRequest>  request,
                           CefRefPtr<CefResponse> response,
                           URLRequestStatus       status,
                           int64_t                received_content_length) override
    {
        Override(
            "OnResourceLoadComplete",
            browser,
            frame,
            request,
            response,
            status,
            received_content_length);
    }

    void
    OnProtocolExecution(CefRefPtr<CefBrowser> browser,
                        CefRefPtr<CefFrame>   frame,
                        CefRefPtr<CefRequest> request,
                        bool&                 allow_os_execution) override
    {
        Override(
            "OnProtocolExecution",
            browser,
            frame,
            request,
            CefPyOut(allow_os_execution));
    }
};

class CefCookieAccessFilterPyToCpp : public CefPyToCppRefCounted<CefCookieAccessFilter>
{
public:
    bool
    CanSendCookie(CefRefPtr<CefBrowser> browser,
                  CefRefPtr<CefFrame>   frame,
                  CefRefPtr<CefRequest> request,
                  const CefCookie&      cookie) override
    {
        return Override<bool>(
            "CanSendCookie",
            browser,
            frame,
            request,
            cookie)
            .value_or(true);
    }

    bool
    CanSaveCookie(CefRefPtr<CefBrowser>  browser,
                  CefRefPtr<CefFrame>    frame,
                  CefRefPtr<CefRequest>  request,
                  CefRefPtr<CefResponse> response,
                  const CefCookie&       cookie) override
    {
        return Override<bool>(
            "CanSaveCookie",
            browser,
            frame,
            request,
            response,
            cookie)
            .value_or(true);
    }
};

void
BindCefResourceRequestHandler(py::module_& m)
{
    py::class_<
        CefResourceRequestHandler,
        CefResourceRequestHandlerPyToCpp,
        CefRefPtr<CefResourceRequestHandler>> handler(
        m, "CefResourceRequestHandler");

    handler
        .def(py::init<>())
        .def("GetCookieAccessFilter",     &CefResourceRequestHandler::GetCookieAccessFilter)
        .def("OnBeforeResourceLoad",      &CefResourceRequestHandler::OnBeforeResourceLoad)
        .def("GetResourceHandler",        &CefResourceRequestHandler::GetResourceHandler)
        .def("OnResourceRedirect",        CefPyWrap(&CefResourceRequestHandler::OnResourceRedirect))
        .def("OnResourceResponse",        &CefResourceRequestHandler::OnResourceResponse)
        .def("GetResourceResponseFilter", &CefResourceRequestHandler::GetResourceResponseFilter)
        .def("OnResourceLoadComplete",    &CefResourceRequestHandler::OnResourceLoadComplete)
        .def("OnProtocolExecution",       CefPyWrap(&CefResourceRequestHandler::OnProtocolExecution));

    handler.attr("ReturnValue")      = m.attr("cef_return_value_t");
    handler.attr("URLRequestStatus") = m.attr("cef_urlrequest_status_t");

    py::class_<
        CefCookieAccessFilter,
        CefCookieAccessFilterPyToCpp,
        CefRefPtr<CefCookieAccessFilter>>(m, "CefCookieAccessFilter")
        .def(py::init<>())
        .def("CanSendCookie", &CefCookieAccessFilter::CanSendCookie)
        .def("CanSaveCookie", &CefCookieAccessFilter::CanSaveCookie);
}
