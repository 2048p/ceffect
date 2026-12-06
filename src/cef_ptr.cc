// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

void
BindCefPtr(py::module_& m)
{
    py::class_<CefPyRefPtr> pointer(m, "CefRefPtr");

    pointer
        .def(py::init<>())
        .def(py::init<py::object>())
        .def("get",            &CefPyRefPtr::Get)
        .def("reset",          [](CefPyRefPtr& self) { self.Set(py::none()); })
        .def("swap",           [](CefPyRefPtr& self, CefPyRefPtr& r)
        {
            py::object value = self.Get();
            self.Set(r.Get());
            r.Set(value);
        })
        .def("__bool__",       [](const CefPyRefPtr& self) { return !self.Get().is_none(); })
        .def("__eq__",         [](const CefPyRefPtr& self, const CefPyRefPtr& other) { return self.Get().is(other.Get()); })
        .def("__eq__",         [](const CefPyRefPtr& self, py::object other) { return self.Get().is(other); })
        .def_property("value", &CefPyRefPtr::Get, &CefPyRefPtr::Set);

    pointer.attr("__class_getitem__") = py::module_::import("builtins").attr("classmethod")(
        py::module_::import("types").attr("GenericAlias"));
}
