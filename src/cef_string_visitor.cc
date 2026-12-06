// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_string_visitor.h"

class CefStringVisitorPyToCpp : public CefPyToCppRefCounted<CefStringVisitor>
{
public:
    void
    Visit(const CefString& string) override
    {
        Override("Visit", string);
    }
};

void
BindCefStringVisitor(py::module_& m)
{
    py::class_<
        CefStringVisitor,
        CefStringVisitorPyToCpp,
        CefRefPtr<CefStringVisitor>>(m, "CefStringVisitor")
        .def(py::init<>())
        .def("Visit", &CefStringVisitor::Visit);
}
