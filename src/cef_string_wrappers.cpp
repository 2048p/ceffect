// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

template <class Return, class... Args>
auto
Forward(Return (CefString::*method)(Args...))
{
    return [method](PyCefString& self, Args... args) { return (self.string.*method)(std::forward<Args>(args)...); };
}

template <class Return, class... Args>
auto
Forward(Return (CefString::*method)(Args...) const)
{
    return [method](const PyCefString& self, Args... args) { return (self.string.*method)(std::forward<Args>(args)...); };
}

void
BindCefStringWrappers(py::module_& m)
{
    py::class_<PyCefString>(m, "CefString")
        .def(py::init<>())
        .def(py::init([](const CefString& src)
        {
            auto* self   = new PyCefString();
            self->string = src;
            return self;
        }))
        .def("length",       Forward(&CefString::length))
        .def("size",         Forward(&CefString::size))
        .def("empty",        Forward(&CefString::empty))
        .def("compare",      Forward(&CefString::compare))
        .def("clear",        Forward(&CefString::clear))
        .def("swap",         [](PyCefString& self, PyCefString& str) { self.string.swap(str.string); })
        .def("IsOwner",      Forward(&CefString::IsOwner))
        .def("FromASCII",    Forward(&CefString::FromASCII))
        .def("ToString",     Forward(&CefString::ToString))
        .def("FromString",   Forward(static_cast<bool (CefString::*)(const std::string&)>(&CefString::FromString)))
        .def("ToWString",    Forward(&CefString::ToWString))
        .def("FromWString",  Forward(static_cast<bool (CefString::*)(const std::wstring&)>(&CefString::FromWString)))
        .def("ToString16",   Forward(&CefString::ToString16))
        .def("FromString16", Forward(&CefString::FromString16))
        .def("__str__",      [](const PyCefString& self) { return self.string; })
        .def_property("value", [](const PyCefString& self) { return self.string; },
                               [](PyCefString& self, const CefString& value) { self.string = value; });
}
