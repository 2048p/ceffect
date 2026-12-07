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
        .def("get",            [](const CefPyRefPtr& self) { return self.value; })
        .def("reset",          [](CefPyRefPtr& self) { self.value = py::none(); })
        .def("__bool__",       [](const CefPyRefPtr& self) { return !self.value.is_none(); })
        .def(
            "swap",
            [](CefPyRefPtr& self, CefPyRefPtr& other)
            {
                std::swap(self.value, other.value);
            })
        .def(
            "__eq__",
            [](const CefPyRefPtr& self, const CefPyRefPtr& other)
            {
                return self.value.is(other.value);
            })
        .def(
            "__eq__",
            [](const CefPyRefPtr& self, py::object other)
            {
                return self.value.is(other);
            })
        .def_readwrite("value", &CefPyRefPtr::value);

    pointer.attr("__class_getitem__") = py::module_::import("builtins").attr("classmethod")(
        py::module_::import("types").attr("GenericAlias"));
}
