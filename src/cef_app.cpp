#include "cef_python.h"

#include "include/cef_app.h"

class PyCefApp : public PyRefCounted<CefApp>
{
public:
    CefRefPtr<CefBrowserProcessHandler>
    GetBrowserProcessHandler() override
    {
        return Override<CefRefPtr<CefBrowserProcessHandler>>("GetBrowserProcessHandler")
            .value_or(CefApp::GetBrowserProcessHandler());
    }
};

void
BindCefApp(py::module_& m)
{
    py::class_<CefApp, PyCefApp, CefRefPtr<CefApp>>(m, "CefApp")
        .def(py::init<>())
        .def("GetBrowserProcessHandler", &CefApp::GetBrowserProcessHandler);

    m.def("CefExecuteProcess",          &CefExecuteProcess,          py::call_guard<py::gil_scoped_release>());
    m.def("CefInitialize",              &CefInitialize,              py::call_guard<py::gil_scoped_release>());
    m.def("CefGetExitCode",             &CefGetExitCode);
    m.def("CefShutdown",                &CefShutdown,                py::call_guard<py::gil_scoped_release>());
    m.def("CefDoMessageLoopWork",       &CefDoMessageLoopWork,       py::call_guard<py::gil_scoped_release>());
    m.def("CefRunMessageLoop",          &CefRunMessageLoop,          py::call_guard<py::gil_scoped_release>());
    m.def("CefQuitMessageLoop",         &CefQuitMessageLoop);
    m.def("CefSetNestableTasksAllowed", &CefSetNestableTasksAllowed);
}
