// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

void
BindCefStringWrappers(py::module_& m)
{
    py::class_<PyCefString>(m, "CefString")
        .def(py::init<>())
        .def(py::init<const CefString&>())
        .def("length",       &CefString::length)
        .def("size",         &CefString::size)
        .def("empty",        &CefString::empty)
        .def("compare",      &CefString::compare)
        .def("clear",        &CefString::clear)
        .def("swap",         [](PyCefString& self, PyCefString& str) { self.swap(str); })
        .def("IsOwner",      &CefString::IsOwner)
        .def("FromASCII",    &CefString::FromASCII)
        .def("ToString",     &CefString::ToString)
        .def("FromString",   py::overload_cast<const std::string&>(&CefString::FromString))
        .def("ToWString",    &CefString::ToWString)
        .def("FromWString",  py::overload_cast<const std::wstring&>(&CefString::FromWString))
        .def("ToString16",   &CefString::ToString16)
        .def("FromString16", py::overload_cast<const std::u16string&>(&CefString::FromString16))
        .def("__str__",      [](const PyCefString& self) -> const CefString& { return self; })
        .def_property("value", [](const PyCefString& self) -> const CefString& { return self; },
                               [](PyCefString& self, const CefString& value) { self.CefString::operator=(value); });
}
