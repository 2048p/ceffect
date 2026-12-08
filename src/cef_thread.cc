// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_thread.h"

void
BindCefThread(py::module_& m)
{
    using Full = CefRefPtr<CefThread> (*)(
        const CefString&,
        cef_thread_priority_t,
        cef_message_loop_type_t,
        bool,
        cef_com_init_mode_t);
    using Named = CefRefPtr<CefThread> (*)(const CefString&);

    py::class_<CefThread, CefRefPtr<CefThread>>(m, "CefThread")
        .def_static("CreateThread", static_cast<Full>(&CefThread::CreateThread))
        .def_static("CreateThread", static_cast<Named>(&CefThread::CreateThread))
        .def("GetTaskRunner",       &CefThread::GetTaskRunner)
        .def("GetPlatformThreadId", &CefThread::GetPlatformThreadId)
        .def("Stop",                CefPyWrap<py::gil_scoped_release>(&CefThread::Stop))
        .def("IsRunning",           &CefThread::IsRunning);
}
