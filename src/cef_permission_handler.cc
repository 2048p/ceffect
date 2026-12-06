// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_permission_handler.h"

class CefPermissionHandlerPyToCpp : public CefPyToCppRefCounted<CefPermissionHandler>
{
public:
    bool
    OnRequestMediaAccessPermission(CefRefPtr<CefBrowser>             browser,
                                   CefRefPtr<CefFrame>               frame,
                                   const CefString&                  requesting_origin,
                                   uint32_t                          requested_permissions,
                                   CefRefPtr<CefMediaAccessCallback> callback) override
    {
        return Override<bool>(
            "OnRequestMediaAccessPermission",
            browser,
            frame,
            requesting_origin,
            requested_permissions,
            callback)
            .value_or(false);
    }

    bool
    OnShowPermissionPrompt(CefRefPtr<CefBrowser>                  browser,
                           uint64_t                               prompt_id,
                           const CefString&                       requesting_origin,
                           uint32_t                               requested_permissions,
                           CefRefPtr<CefPermissionPromptCallback> callback) override
    {
        return Override<bool>(
            "OnShowPermissionPrompt",
            browser,
            prompt_id,
            requesting_origin,
            requested_permissions,
            callback)
            .value_or(false);
    }

    void
    OnDismissPermissionPrompt(CefRefPtr<CefBrowser>           browser,
                              uint64_t                        prompt_id,
                              cef_permission_request_result_t result) override
    {
        Override("OnDismissPermissionPrompt", browser, prompt_id, result);
    }
};

void
BindCefPermissionHandler(py::module_& m)
{
    py::class_<
        CefMediaAccessCallback,
        CefRefPtr<CefMediaAccessCallback>>(m, "CefMediaAccessCallback")
        .def("Continue", &CefMediaAccessCallback::Continue)
        .def("Cancel",   &CefMediaAccessCallback::Cancel);

    py::class_<
        CefPermissionPromptCallback,
        CefRefPtr<CefPermissionPromptCallback>>(m, "CefPermissionPromptCallback")
        .def("Continue", &CefPermissionPromptCallback::Continue);

    py::class_<
        CefPermissionHandler,
        CefPermissionHandlerPyToCpp,
        CefRefPtr<CefPermissionHandler>>(
        m, "CefPermissionHandler")
        .def(py::init<>())
        .def("OnRequestMediaAccessPermission", &CefPermissionHandler::OnRequestMediaAccessPermission)
        .def("OnShowPermissionPrompt",         &CefPermissionHandler::OnShowPermissionPrompt)
        .def("OnDismissPermissionPrompt",      &CefPermissionHandler::OnDismissPermissionPrompt);
}
