// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_task.h"

class CefTaskPyToCpp : public CefPyToCppRefCounted<CefTask>
{
public:
    void
    Execute() override
    {
        Override("Execute");
    }
};

void
BindCefTask(py::module_& m)
{
    py::class_<CefTask, CefTaskPyToCpp, CefRefPtr<CefTask>>(m, "CefTask")
        .def(py::init<>())
        .def("Execute", &CefTask::Execute);

    py::class_<CefTaskRunner, CefRefPtr<CefTaskRunner>>(m, "CefTaskRunner")
        .def_static("GetForCurrentThread", &CefTaskRunner::GetForCurrentThread)
        .def_static("GetForThread",        &CefTaskRunner::GetForThread)
        .def("IsSame",                     &CefTaskRunner::IsSame)
        .def("BelongsToCurrentThread",     &CefTaskRunner::BelongsToCurrentThread)
        .def("BelongsToThread",            &CefTaskRunner::BelongsToThread)
        .def("PostTask",                   &CefTaskRunner::PostTask)
        .def("PostDelayedTask",            &CefTaskRunner::PostDelayedTask);

    m.attr("CefThreadId") = m.attr("cef_thread_id_t");

    m.def("CefCurrentlyOn",     &CefCurrentlyOn);
    m.def("CefPostTask",        &CefPostTask);
    m.def("CefPostDelayedTask", &CefPostDelayedTask);
}
