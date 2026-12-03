// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_devtools_message_observer.h"

// The messages are UTF-8 JSON that's only valid during the call, Python gets
// memoryviews of them.
class PyCefDevToolsMessageObserver : public PyRefCounted<CefDevToolsMessageObserver>
{
public:
    bool
    OnDevToolsMessage(CefRefPtr<CefBrowser> browser, const void* message, size_t message_size) override
    {
        return Override<bool>("OnDevToolsMessage", browser, Memory{message, message_size, true}, message_size)
            .value_or(false);
    }

    void
    OnDevToolsMethodResult(CefRefPtr<CefBrowser> browser, int message_id, bool success, const void* result,
                           size_t result_size) override
    {
        Override("OnDevToolsMethodResult", browser, message_id, success, Memory{result, result_size, true},
                 result_size);
    }

    void
    OnDevToolsEvent(CefRefPtr<CefBrowser> browser, const CefString& method, const void* params,
                    size_t params_size) override
    {
        Override("OnDevToolsEvent", browser, method, Memory{params, params_size, true}, params_size);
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

    py::class_<Observer, PyCefDevToolsMessageObserver, CefRefPtr<Observer>>(m, "CefDevToolsMessageObserver")
        .def(py::init<>())
        .def("OnDevToolsMessage", [](Observer& self, CefRefPtr<CefBrowser> browser, std::optional<py::buffer> message,
                                     size_t message_size)
        {
            return self.OnDevToolsMessage(browser, message ? Buffer(*message, message_size, false) : nullptr,
                                          message_size);
        })
        .def("OnDevToolsMethodResult", [](Observer& self, CefRefPtr<CefBrowser> browser, int message_id, bool success,
                                          std::optional<py::buffer> result, size_t result_size)
        {
            self.OnDevToolsMethodResult(browser, message_id, success,
                                        result ? Buffer(*result, result_size, false) : nullptr, result_size);
        })
        .def("OnDevToolsEvent", [](Observer& self, CefRefPtr<CefBrowser> browser, const CefString& method,
                                   std::optional<py::buffer> params, size_t params_size)
        {
            self.OnDevToolsEvent(browser, method, params ? Buffer(*params, params_size, false) : nullptr,
                                 params_size);
        })
        .def("OnDevToolsAgentAttached", &Observer::OnDevToolsAgentAttached)
        .def("OnDevToolsAgentDetached", &Observer::OnDevToolsAgentDetached);
}
