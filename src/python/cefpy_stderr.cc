// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_stderr.h"

#include "python/cefpy_log_writer.h"

namespace py = pybind11;

void
CefPyRedirectStderr(py::module_& m)
{
    py::class_<CefPyLogWriter>(m, "_LogWriter")
        .def(py::init<>())
        .def("write", &CefPyLogWriter::write)
        .def("flush", &CefPyLogWriter::flush);

    py::module_ sys = py::module_::import("sys");

    if (!sys.attr("stderr").is_none())
        return;

    sys.attr("stderr") = CefPyGetBrowserStderr();

    if (!sys.attr("stderr").is_none())
        return;

    sys.attr("stderr") = m.attr("_LogWriter")();
}
