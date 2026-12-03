#include "cef_python.h"

#include "include/cef_browser_process_handler.h"

class PyCefBrowserProcessHandler : public PyRefCounted<CefBrowserProcessHandler>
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
        return Override<CefRefPtr<CefClient>>("GetDefaultClient").value_or(CefBrowserProcessHandler::GetDefaultClient());
    }
};

void
BindCefBrowserProcessHandler(py::module_& m)
{
    py::class_<CefBrowserProcessHandler, PyCefBrowserProcessHandler, CefRefPtr<CefBrowserProcessHandler>>(m, "CefBrowserProcessHandler")
        .def(py::init<>())
        .def("OnContextInitialized",      &CefBrowserProcessHandler::OnContextInitialized)
        .def("OnScheduleMessagePumpWork", &CefBrowserProcessHandler::OnScheduleMessagePumpWork)
        .def("GetDefaultClient",          &CefBrowserProcessHandler::GetDefaultClient);
}
