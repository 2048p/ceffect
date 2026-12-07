// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

template <class Return, class... Args>
auto
Forward(Return (CefString::*method)(Args...))
{
    return [method](CefPyString& self, Args... args)
    {
        return (self.string.*method)(std::forward<Args>(args)...);
    };
}

template <class Return, class... Args>
auto
Forward(Return (CefString::*method)(Args...) const)
{
    return [method](const CefPyString& self, Args... args)
    {
        return (self.string.*method)(std::forward<Args>(args)...);
    };
}

void
BindCefStringWrappers(py::module_& m)
{
    py::class_<CefPyString>(m, "CefString")
        .def(py::init<>())
        .def(py::init<const CefString&>())
        .def("length",         Forward(&CefString::length))
        .def("size",           Forward(&CefString::size))
        .def("empty",          Forward(&CefString::empty))
        .def("compare",        Forward(&CefString::compare))
        .def("clear",          Forward(&CefString::clear))
        .def("IsOwner",        Forward(&CefString::IsOwner))
        .def("FromASCII",      Forward(&CefString::FromASCII))
        .def("ToString",       Forward(&CefString::ToString))
        .def("FromString",     Forward(py::overload_cast<const std::string&>(&CefString::FromString)))
        .def("ToWString",      Forward(&CefString::ToWString))
        .def("FromWString",    Forward(py::overload_cast<const std::wstring&>(&CefString::FromWString)))
        .def("ToString16",     Forward(&CefString::ToString16))
        .def("FromString16",   Forward(py::overload_cast<const std::u16string&>(&CefString::FromString16)))
        .def("__str__",        [](const CefPyString& self) { return self.string; })
        .def(
            "swap",
            [](CefPyString& self, CefPyString& str)
            {
                self.string.swap(str.string);
            })
        .def_property(
            "value",
            [](const CefPyString& self) { return self.string; },
            [](CefPyString& self, const CefString& new_string)
            {
                self.string = new_string;
            });
}
