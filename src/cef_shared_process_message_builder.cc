// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_shared_process_message_builder.h"

void
BindCefSharedProcessMessageBuilder(py::module_& m)
{
    py::class_<CefSharedProcessMessageBuilder, CefRefPtr<CefSharedProcessMessageBuilder>>(
        m, "CefSharedProcessMessageBuilder", py::buffer_protocol())
        .def_buffer([](CefSharedProcessMessageBuilder& self)
        {
            if (!self.Memory())
                throw py::buffer_error("invalid builder");

            return py::buffer_info(self.Memory(), 1, "B", static_cast<py::ssize_t>(self.Size()), false);
        })
        .def_static("Create", &CefSharedProcessMessageBuilder::Create)
        .def("IsValid",       &CefSharedProcessMessageBuilder::IsValid)
        .def("Size",          &CefSharedProcessMessageBuilder::Size)
        .def("Memory",        [](py::object self) -> py::object
        {
            if (!self.cast<CefSharedProcessMessageBuilder&>().Memory())
                return py::none();

            return py::memoryview(self);
        })
        .def("Build",         &CefSharedProcessMessageBuilder::Build);
}
