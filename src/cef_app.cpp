// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_app.h"

#if DCHECK_IS_ON()
#include "libcef_dll/shutdown_checker.h"

// Python doesn't free everything when it exits, so a CEF object still referenced then
// never reaches CEF's shutdown checker like it would in C++. This checks the ones CEF
// made, Python's own implementations are subclasses and can outlive CEF.
void
AssertReleasedAtExit()
{
    for (auto& [pointer, instance] : py::detail::get_internals().registered_instances)
    {
        PyTypeObject* type = Py_TYPE(instance);
        const auto&   info = py::detail::all_type_info(type);

        if (info.size() == 1 && info[0]->type == type && info[0]->holder_enum_v == py::detail::holder_enum_t::custom_holder)
            shutdown_checker::AssertNotShutdown();
    }
}
#endif

class PyCefApp : public PyRefCounted<CefApp>
{
public:
    void
    OnBeforeCommandLineProcessing(const CefString& process_type, CefRefPtr<CefCommandLine> command_line) override
    {
        Override("OnBeforeCommandLineProcessing", process_type, command_line);
    }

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
        .def("OnBeforeCommandLineProcessing", &CefApp::OnBeforeCommandLineProcessing)
        .def("GetBrowserProcessHandler",      &CefApp::GetBrowserProcessHandler);

    m.def("CefExecuteProcess",          &CefExecuteProcess,          py::call_guard<py::gil_scoped_release>());
    m.def("CefInitialize",              &CefInitialize,              py::call_guard<py::gil_scoped_release>());
    m.def("CefGetExitCode",             &CefGetExitCode);
    m.def("CefShutdown",                &CefShutdown,                py::call_guard<py::gil_scoped_release>());
    m.def("CefDoMessageLoopWork",       &CefDoMessageLoopWork,       py::call_guard<py::gil_scoped_release>());
    m.def("CefRunMessageLoop",          &CefRunMessageLoop,          py::call_guard<py::gil_scoped_release>());
    m.def("CefQuitMessageLoop",         &CefQuitMessageLoop);
    m.def("CefSetNestableTasksAllowed", &CefSetNestableTasksAllowed);

#if DCHECK_IS_ON()
    py::module_::import("atexit").attr("register")(py::cpp_function(&AssertReleasedAtExit));
#endif
}
