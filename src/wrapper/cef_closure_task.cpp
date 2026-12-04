// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_closure_task.h"

// A Python callable is the closure of these overloads, None isn't one.
void
BindCefClosureTask(py::module_& m)
{
    using Closure = const base::RepeatingClosure&;

    m.def("CefCreateClosureTask", py::overload_cast<Closure>(&CefCreateClosureTask), py::arg().none(false));
    m.def("CefPostTask",          py::overload_cast<CefThreadId, Closure>(&CefPostTask), py::arg(), py::arg().none(false));
    m.def("CefPostDelayedTask",   py::overload_cast<CefThreadId, Closure, int64_t>(&CefPostDelayedTask),
                                  py::arg(), py::arg().none(false), py::arg());
}
