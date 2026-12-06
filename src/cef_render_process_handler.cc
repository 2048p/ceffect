// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_render_process_handler.h"

class CefRenderProcessHandlerPyToCpp : public CefPyToCppRefCounted<CefRenderProcessHandler>
{
public:
    void
    OnWebKitInitialized() override
    {
        Override("OnWebKitInitialized");
    }

    void
    OnBrowserCreated(CefRefPtr<CefBrowser>         browser,
                     CefRefPtr<CefDictionaryValue> extra_info) override
    {
        Override("OnBrowserCreated", browser, extra_info);
    }

    void
    OnBrowserDestroyed(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnBrowserDestroyed", browser);
    }

    CefRefPtr<CefLoadHandler>
    GetLoadHandler() override
    {
        return Override<CefRefPtr<CefLoadHandler>>("GetLoadHandler")
            .value_or(nullptr);
    }

    void
    OnContextCreated(CefRefPtr<CefBrowser>   browser,
                     CefRefPtr<CefFrame>     frame,
                     CefRefPtr<CefV8Context> context) override
    {
        Override("OnContextCreated", browser, frame, context);
    }

    void
    OnContextReleased(CefRefPtr<CefBrowser>   browser,
                      CefRefPtr<CefFrame>     frame,
                      CefRefPtr<CefV8Context> context) override
    {
        Override("OnContextReleased", browser, frame, context);
    }

    void
    OnUncaughtException(CefRefPtr<CefBrowser>      browser,
                        CefRefPtr<CefFrame>        frame,
                        CefRefPtr<CefV8Context>    context,
                        CefRefPtr<CefV8Exception>  exception,
                        CefRefPtr<CefV8StackTrace> stackTrace) override
    {
        Override(
            "OnUncaughtException",
            browser,
            frame,
            context,
            exception,
            stackTrace);
    }

    void
    OnFocusedNodeChanged(CefRefPtr<CefBrowser> browser,
                         CefRefPtr<CefFrame>   frame,
                         CefRefPtr<CefDOMNode> node) override
    {
        Override("OnFocusedNodeChanged", browser, frame, node);
    }

    bool
    OnProcessMessageReceived(CefRefPtr<CefBrowser>        browser,
                             CefRefPtr<CefFrame>          frame,
                             CefProcessId                 source_process,
                             CefRefPtr<CefProcessMessage> message) override
    {
        return Override<bool>(
            "OnProcessMessageReceived",
            browser,
            frame,
            source_process,
            message)
            .value_or(false);
    }
};

void
BindCefRenderProcessHandler(py::module_& m)
{
    py::class_<
        CefRenderProcessHandler,
        CefRenderProcessHandlerPyToCpp,
        CefRefPtr<CefRenderProcessHandler>> handler(
        m, "CefRenderProcessHandler");

    handler
        .def(py::init<>())
        .def("OnWebKitInitialized",      &CefRenderProcessHandler::OnWebKitInitialized)
        .def("OnBrowserCreated",         &CefRenderProcessHandler::OnBrowserCreated)
        .def("OnBrowserDestroyed",       &CefRenderProcessHandler::OnBrowserDestroyed)
        .def("GetLoadHandler",           &CefRenderProcessHandler::GetLoadHandler)
        .def("OnContextCreated",         &CefRenderProcessHandler::OnContextCreated)
        .def("OnContextReleased",        &CefRenderProcessHandler::OnContextReleased)
        .def("OnUncaughtException",      &CefRenderProcessHandler::OnUncaughtException)
        .def("OnFocusedNodeChanged",     &CefRenderProcessHandler::OnFocusedNodeChanged)
        .def("OnProcessMessageReceived", &CefRenderProcessHandler::OnProcessMessageReceived);

    handler.attr("NavigationType") = m.attr("cef_navigation_type_t");
}
