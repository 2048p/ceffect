// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_request_handler.h"

class CefRequestHandlerPyToCpp : public CefPyToCppRefCounted<CefRequestHandler>
{
public:
    bool
    OnBeforeBrowse(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, CefRefPtr<CefRequest> request,
                   bool user_gesture, bool is_redirect) override
    {
        return Override<bool>("OnBeforeBrowse", browser, frame, request, user_gesture, is_redirect).value_or(false);
    }

    bool
    OnOpenURLFromTab(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, const CefString& target_url,
                     WindowOpenDisposition target_disposition, bool user_gesture) override
    {
        return Override<bool>("OnOpenURLFromTab", browser, frame, target_url, target_disposition, user_gesture)
            .value_or(false);
    }

    CefRefPtr<CefResourceRequestHandler>
    GetResourceRequestHandler(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, CefRefPtr<CefRequest> request,
                              bool is_navigation, bool is_download, const CefString& request_initiator,
                              bool& disable_default_handling) override
    {
        return Override<CefRefPtr<CefResourceRequestHandler>>("GetResourceRequestHandler", browser, frame, request,
                                                              is_navigation, is_download, request_initiator,
                                                              CefPyOut(disable_default_handling))
            .value_or(nullptr);
    }

    bool
    GetAuthCredentials(CefRefPtr<CefBrowser> browser, const CefString& origin_url, bool isProxy, const CefString& host,
                       int port, const CefString& realm, const CefString& scheme,
                       CefRefPtr<CefAuthCallback> callback) override
    {
        return Override<bool>("GetAuthCredentials", browser, origin_url, isProxy, host, port, realm, scheme, callback)
            .value_or(false);
    }

