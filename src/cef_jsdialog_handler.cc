// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_jsdialog_handler.h"

class CefJSDialogHandlerPyToCpp : public CefPyToCppRefCounted<CefJSDialogHandler>
{
public:
    bool
    OnJSDialog(CefRefPtr<CefBrowser>          browser,
               const CefString&               origin_url,
               JSDialogType                   dialog_type,
               const CefString&               message_text,
               const CefString&               default_prompt_text,
               CefRefPtr<CefJSDialogCallback> callback,
               bool&                          suppress_message) override
    {
        return Override<bool>(
            "OnJSDialog",
            browser,
            origin_url,
            dialog_type,
            message_text,
            default_prompt_text,
            callback,
            CefPyOut(suppress_message))
            .value_or(false);
    }

    bool
    OnBeforeUnloadDialog(CefRefPtr<CefBrowser>          browser,
                         const CefString&               message_text,
                         bool                           is_reload,
                         CefRefPtr<CefJSDialogCallback> callback) override
    {
        return Override<bool>(
            "OnBeforeUnloadDialog",
            browser,
            message_text,
            is_reload,
            callback)
            .value_or(false);
    }

    void
    OnResetDialogState(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnResetDialogState", browser);
    }

    void
    OnDialogClosed(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnDialogClosed", browser);
    }
};

void
BindCefJSDialogHandler(py::module_& m)
{
    py::class_<
        CefJSDialogCallback,
        CefRefPtr<CefJSDialogCallback>>(m, "CefJSDialogCallback")
        .def("Continue", &CefJSDialogCallback::Continue);

    py::class_<
        CefJSDialogHandler,
        CefJSDialogHandlerPyToCpp,
        CefRefPtr<CefJSDialogHandler>> handler(
        m, "CefJSDialogHandler");

    handler
        .def(py::init<>())
        .def("OnJSDialog",           CefPyWrap(&CefJSDialogHandler::OnJSDialog))
        .def("OnBeforeUnloadDialog", &CefJSDialogHandler::OnBeforeUnloadDialog)
        .def("OnResetDialogState",   &CefJSDialogHandler::OnResetDialogState)
        .def("OnDialogClosed",       &CefJSDialogHandler::OnDialogClosed);

    handler.attr("JSDialogType") = m.attr("cef_jsdialog_type_t");
}
