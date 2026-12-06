// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_shared_memory_region.h"

void
BindCefSharedMemoryRegion(py::module_& m)
{
    py::class_<CefSharedMemoryRegion, CefRefPtr<CefSharedMemoryRegion>>(m, "CefSharedMemoryRegion", py::buffer_protocol())
        .def_buffer([](CefSharedMemoryRegion& self)
        {
            if (!self.Memory())
                throw py::buffer_error("invalid region");

            return py::buffer_info(self.Memory(), 1, "B", static_cast<py::ssize_t>(self.Size()), true);
        })
        .def("IsValid", &CefSharedMemoryRegion::IsValid)
        .def("Size",    &CefSharedMemoryRegion::Size)
        .def("Memory",  [](py::object self) -> py::object
        {
            if (!self.cast<CefSharedMemoryRegion&>().Memory())
                return py::none();

            return py::memoryview(self);
        });
}
