// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_message_router.h"

using BrowserSide = CefMessageRouterBrowserSide;
using Callback    = BrowserSide::Callback;
using Handler     = BrowserSide::Handler;

class PyHandler : public Handler
{
public:
    bool
    OnQuery(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, int64_t query_id, const CefString& request,
            bool persistent, CefRefPtr<Callback> callback) override
    {
        return CallOverride<bool>(static_cast<const Handler*>(this), "OnQuery", browser, frame, query_id, request,
                                  persistent, callback)
            .value_or(false);
    }

    // The request can't be changed, Python gets it read-only.
    bool
    OnQuery(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, int64_t query_id,
            CefRefPtr<const CefBinaryBuffer> request, bool persistent, CefRefPtr<Callback> callback) override
    {
        CefRefPtr<CefBinaryBuffer> buffer = const_cast<CefBinaryBuffer*>(request.get());

        return CallOverride<bool>(static_cast<const Handler*>(this), "OnQuery", browser, frame, query_id, buffer,
                                  persistent, callback)
            .value_or(false);
    }

