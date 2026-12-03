// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

void
BindCefPtr(py::module_& m)
{
    py::class_<PyCefRefPtr> pointer(m, "CefRefPtr");

    pointer
        .def(py::init<>())
        .def(py::init([](py::object p)
        {
            PyCefRefPtr pointer;
            pointer.Set(p);
            return pointer;
        }))
        .def("get",      &PyCefRefPtr::Get)
        .def("reset",    [](PyCefRefPtr& self) { self.Set(py::none()); })
        .def("swap",     [](PyCefRefPtr& self, PyCefRefPtr& r)
        {
            py::object value = self.Get();
            self.Set(r.Get());
            r.Set(value);
        })
        .def("__bool__", [](const PyCefRefPtr& self) { return !self.Get().is_none(); })
        .def("__eq__",   [](const PyCefRefPtr& self, const PyCefRefPtr& other) { return self.Get().is(other.Get()); })
        .def("__eq__",   [](const PyCefRefPtr& self, py::object other) { return self.Get().is(other); })
        .def_property("value", &PyCefRefPtr::Get, &PyCefRefPtr::Set);

    pointer.attr("__class_getitem__") = py::module_::import("builtins").attr("classmethod")(
        py::module_::import("types").attr("GenericAlias"));
}
