// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_resource_handler.h"

// The defaults write the out parameters, so they only run when Python doesn't
// override the method, never after it did.
class PyCefResourceHandler : public PyRefCounted<CefResourceHandler>
{
public:
    bool
    Open(CefRefPtr<CefRequest> request, bool& handle_request, CefRefPtr<CefCallback> callback) override
    {
        if (auto result = Override<bool>("Open", request, CType(handle_request), callback))
            return *result;

        return CefResourceHandler::Open(request, handle_request, callback);
    }

    bool
    ProcessRequest(CefRefPtr<CefRequest> request, CefRefPtr<CefCallback> callback) override
    {
        return Override<bool>("ProcessRequest", request, callback)
            .value_or(CefResourceHandler::ProcessRequest(request, callback));
    }

    void
    GetResponseHeaders(CefRefPtr<CefResponse> response, int64_t& response_length, CefString& redirectUrl) override
    {
        PyCefString redirect(redirectUrl);

        Override("GetResponseHeaders", response, CType(response_length), &redirect);
    }

    bool
    Skip(int64_t bytes_to_skip, int64_t& bytes_skipped, CefRefPtr<CefResourceSkipCallback> callback) override
    {
        if (auto result = Override<bool>("Skip", bytes_to_skip, CType(bytes_skipped), callback))
            return *result;

        return CefResourceHandler::Skip(bytes_to_skip, bytes_skipped, callback);
    }

