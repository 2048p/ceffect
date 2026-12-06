// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_browser.h"
#include "include/cef_devtools_message_observer.h"

class CefDevToolsMessageObserverPyToCpp : public CefPyToCppRefCounted<CefDevToolsMessageObserver>
{
public:
    bool
    OnDevToolsMessage(CefRefPtr<CefBrowser> browser,
                      const void*           message,
                      size_t                message_size) override
    {
        return Override<bool>(
            "OnDevToolsMessage",
            browser,
            CefPyMemory{message, message_size, true},
            message_size)
            .value_or(false);
    }

    void
    OnDevToolsMethodResult(CefRefPtr<CefBrowser> browser,
                           int                   message_id,
                           bool                  success,
                           const void*           result,
                           size_t                result_size) override
    {
        Override(
            "OnDevToolsMethodResult",
            browser,
            message_id,
            success,
            CefPyMemory{result, result_size, true},
            result_size);
    }

    void
    OnDevToolsEvent(CefRefPtr<CefBrowser> browser,
                    const CefString&      method,
                    const void*           params,
                    size_t                params_size) override
    {
        Override(
            "OnDevToolsEvent",
            browser,
            method,
            CefPyMemory{params, params_size, true},
            params_size);
    }

    void
    OnDevToolsAgentAttached(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnDevToolsAgentAttached", browser);
    }

    void
    OnDevToolsAgentDetached(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnDevToolsAgentDetached", browser);
    }
};

void
BindCefDevToolsMessageObserver(py::module_& m)
{
    using Observer = CefDevToolsMessageObserver;

    py::class_<
        Observer,
        CefDevToolsMessageObserverPyToCpp,
        CefRefPtr<Observer>>(m, "CefDevToolsMessageObserver")
        .def(py::init<>())
        .def("OnDevToolsMessage",       CefPyWrap(&Observer::OnDevToolsMessage))
        .def("OnDevToolsMethodResult",  CefPyWrap(&Observer::OnDevToolsMethodResult))
        .def("OnDevToolsEvent",         CefPyWrap(&Observer::OnDevToolsEvent))
        .def("OnDevToolsAgentAttached", &Observer::OnDevToolsAgentAttached)
        .def("OnDevToolsAgentDetached", &Observer::OnDevToolsAgentDetached);
}
