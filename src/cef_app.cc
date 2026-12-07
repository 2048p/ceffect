// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_app.h"
#include "python/cefpy_execute_process.h"
#include "python/cefpy_shutdown_checker.h"

class CefAppPyToCpp : public CefPyToCppRefCounted<CefApp>
{
public:
    void
    OnBeforeCommandLineProcessing(const CefString&          process_type,
                                  CefRefPtr<CefCommandLine> command_line) override
    {
        Override("OnBeforeCommandLineProcessing", process_type, command_line);
    }

    void
    OnRegisterCustomSchemes(CefRawPtr<CefSchemeRegistrar> registrar) override
    {
        Override("OnRegisterCustomSchemes", registrar);
    }

    CefRefPtr<CefBrowserProcessHandler>
    GetBrowserProcessHandler() override
    {
        return Override<CefRefPtr<CefBrowserProcessHandler>>("GetBrowserProcessHandler")
            .value_or(nullptr);
    }

    CefRefPtr<CefRenderProcessHandler>
    GetRenderProcessHandler() override
    {
        return Override<CefRefPtr<CefRenderProcessHandler>>("GetRenderProcessHandler")
            .value_or(nullptr);
    }
};

void
BindCefApp(py::module_& m)
{
    py::class_<CefApp, CefAppPyToCpp, CefRefPtr<CefApp>>(m, "CefApp")
        .def(py::init<>())
        .def("OnBeforeCommandLineProcessing", &CefApp::OnBeforeCommandLineProcessing)
        .def("OnRegisterCustomSchemes",       &CefApp::OnRegisterCustomSchemes)
        .def("GetBrowserProcessHandler",      &CefApp::GetBrowserProcessHandler)
        .def("GetRenderProcessHandler",       &CefApp::GetRenderProcessHandler);

#if defined(OS_WIN)
    m.def(
        "CefExecuteProcess",
        &CefExecuteProcess,
        py::call_guard<py::gil_scoped_release>());
#else
    m.def("CefExecuteProcess",          &CefPyExecuteProcess);
#endif
    m.def(
        "CefInitialize",
        &CefInitialize,
        py::call_guard<py::gil_scoped_release>());
    m.def("CefGetExitCode",             &CefGetExitCode);
    m.def(
        "CefShutdown",
        &CefShutdown,
        py::call_guard<py::gil_scoped_release>());
    m.def(
        "CefDoMessageLoopWork",
        &CefDoMessageLoopWork,
        py::call_guard<py::gil_scoped_release>());
    m.def(
        "CefRunMessageLoop",
        &CefRunMessageLoop,
        py::call_guard<py::gil_scoped_release>());
    m.def("CefQuitMessageLoop",         &CefQuitMessageLoop);
    m.def("CefSetNestableTasksAllowed", &CefSetNestableTasksAllowed);

#if DCHECK_IS_ON()
    py::module_::import("atexit").attr("register")(
        py::cpp_function(&CefPyAssertReleasedAtExit));
#endif
}
