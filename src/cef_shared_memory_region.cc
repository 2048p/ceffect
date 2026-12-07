// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_shared_memory_region.h"

void
BindCefSharedMemoryRegion(py::module_& m)
{
    py::class_<
        CefSharedMemoryRegion,
        CefRefPtr<CefSharedMemoryRegion>>(
        m, "CefSharedMemoryRegion", py::buffer_protocol())
        .def_buffer(CefPyBufferOf(
            &CefSharedMemoryRegion::Memory,
            &CefSharedMemoryRegion::Size,
            true,
            "invalid region"))
        .def("IsValid", &CefSharedMemoryRegion::IsValid)
        .def("Size",    &CefSharedMemoryRegion::Size)
        .def("Memory",  CefPyMemoryOf(&CefSharedMemoryRegion::Memory));
}
