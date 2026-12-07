// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_shared_process_message_builder.h"

void
BindCefSharedProcessMessageBuilder(py::module_& m)
{
    py::class_<
        CefSharedProcessMessageBuilder,
        CefRefPtr<CefSharedProcessMessageBuilder>>(
        m, "CefSharedProcessMessageBuilder", py::buffer_protocol())
        .def_buffer(CefPyBufferOf(
            &CefSharedProcessMessageBuilder::Memory,
            &CefSharedProcessMessageBuilder::Size,
            false,
            "invalid builder"))
        .def_static("Create", &CefSharedProcessMessageBuilder::Create)
        .def("IsValid",       &CefSharedProcessMessageBuilder::IsValid)
        .def("Size",          &CefSharedProcessMessageBuilder::Size)
        .def("Memory",        CefPyMemoryOf(&CefSharedProcessMessageBuilder::Memory))
        .def("Build",         &CefSharedProcessMessageBuilder::Build);
}
