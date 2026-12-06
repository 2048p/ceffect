// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_browser_process_handler.h"

class CefBrowserProcessHandlerPyToCpp : public CefPyToCppRefCounted<CefBrowserProcessHandler>
{
public:
    void
    OnContextInitialized() override
    {
        Override<void>("OnContextInitialized");
    }

    void
    OnScheduleMessagePumpWork(int64_t delay_ms) override
    {
        Override<void>("OnScheduleMessagePumpWork", delay_ms);
    }

    CefRefPtr<CefClient>
    GetDefaultClient() override
    {
        return Override<CefRefPtr<CefClient>>("GetDefaultClient")
            .value_or(nullptr);
    }
};

void
BindCefBrowserProcessHandler(py::module_& m)
{
    py::class_<
        CefBrowserProcessHandler,
        CefBrowserProcessHandlerPyToCpp,
        CefRefPtr<CefBrowserProcessHandler>>(m, "CefBrowserProcessHandler")
        .def(py::init<>())
        .def("OnContextInitialized",      &CefBrowserProcessHandler::OnContextInitialized)
        .def("OnScheduleMessagePumpWork", &CefBrowserProcessHandler::OnScheduleMessagePumpWork)
        .def("GetDefaultClient",          &CefBrowserProcessHandler::GetDefaultClient);
}
