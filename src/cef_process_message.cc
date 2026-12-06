// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_process_message.h"

void
BindCefProcessMessage(py::module_& m)
{
    py::class_<CefProcessMessage, CefRefPtr<CefProcessMessage>>(m, "CefProcessMessage")
        .def_static("Create",         &CefProcessMessage::Create)
        .def("IsValid",               &CefProcessMessage::IsValid)
        .def("IsReadOnly",            &CefProcessMessage::IsReadOnly)
        .def("Copy",                  &CefProcessMessage::Copy)
        .def("GetName",               &CefProcessMessage::GetName)
        .def("GetArgumentList",       &CefProcessMessage::GetArgumentList)
        .def("GetSharedMemoryRegion", &CefProcessMessage::GetSharedMemoryRegion);

    m.attr("CefProcessId") = m.attr("cef_process_id_t");
}
