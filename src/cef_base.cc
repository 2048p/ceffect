// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

void
BindCefBase(py::module_& m)
{
    py::class_<
        CefBaseRefCounted,
        CefPyToCppRefCounted<CefBaseRefCounted>,
        CefRefPtr<CefBaseRefCounted>>(m, "CefBaseRefCounted")
        .def(py::init<>())
        .def("HasOneRef",        &CefBaseRefCounted::HasOneRef)
        .def("HasAtLeastOneRef", &CefBaseRefCounted::HasAtLeastOneRef);
}
