// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_waitable_event.h"

void
BindCefWaitableEvent(py::module_& m)
{
    py::class_<CefWaitableEvent, CefRefPtr<CefWaitableEvent>>(m, "CefWaitableEvent")
        .def_static("CreateWaitableEvent", &CefWaitableEvent::CreateWaitableEvent)
        .def("Reset",                      &CefWaitableEvent::Reset)
        .def("Signal",                     &CefWaitableEvent::Signal)
        .def("IsSignaled",                 &CefWaitableEvent::IsSignaled)
        .def("Wait",                       CefPyWrap<py::gil_scoped_release>(&CefWaitableEvent::Wait))
        .def("TimedWait",                  CefPyWrap<py::gil_scoped_release>(&CefWaitableEvent::TimedWait));
}
