// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_app.h"

#if !defined(OS_WIN)
#include <unistd.h>
#endif

#if DCHECK_IS_ON()
#include "libcef_dll/shutdown_checker.h"

// Python doesn't free everything at exit. Its own subclasses can outlive CEF, the
// objects CEF made can't.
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

    void
    OnRegisterCustomSchemes(CefRawPtr<CefSchemeRegistrar> registrar) override
    {
        Override("OnRegisterCustomSchemes", registrar);
    }

    CefRefPtr<CefBrowserProcessHandler>
    GetBrowserProcessHandler() override
    {
        return Override<CefRefPtr<CefBrowserProcessHandler>>("GetBrowserProcessHandler").value_or(nullptr);
    }

    CefRefPtr<CefRenderProcessHandler>
    GetRenderProcessHandler() override
    {
        return Override<CefRefPtr<CefRenderProcessHandler>>("GetRenderProcessHandler").value_or(nullptr);
    }
};

#if !defined(OS_WIN)
// The zygote's children come back with a stack canary of their own, Python's frames
// would fail their check on return.
NO_STACK_PROTECTOR static int
ExecuteProcess(const CefMainArgs& args, CefRefPtr<CefApp> application, void* windows_sandbox_info)
{
    pid_t process = getpid();
    int   exit_code;

    Py_BEGIN_ALLOW_THREADS
    exit_code = CefExecuteProcess(args, application, windows_sandbox_info);
    Py_END_ALLOW_THREADS

    if (getpid() != process)
    {
        for (const char* name : {"stdout", "stderr"})
        {
            PyObject* stream = PySys_GetObject(name);
            PyObject* result = stream && stream != Py_None ? PyObject_CallMethod(stream, "flush", nullptr) : nullptr;

            if (result)
                Py_DECREF(result);
            else
                PyErr_Clear();
        }

        _exit(exit_code);
    }

    return exit_code;
}
#endif

void
BindCefApp(py::module_& m)
{
    py::class_<CefApp, PyCefApp, CefRefPtr<CefApp>>(m, "CefApp")
        .def(py::init<>())
        .def("OnBeforeCommandLineProcessing", &CefApp::OnBeforeCommandLineProcessing)
        .def("OnRegisterCustomSchemes",       &CefApp::OnRegisterCustomSchemes)
        .def("GetBrowserProcessHandler",      &CefApp::GetBrowserProcessHandler)
        .def("GetRenderProcessHandler",       &CefApp::GetRenderProcessHandler);

#if defined(OS_WIN)
    m.def("CefExecuteProcess",          &CefExecuteProcess,          py::call_guard<py::gil_scoped_release>());
#else
    m.def("CefExecuteProcess",          &ExecuteProcess);
#endif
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
