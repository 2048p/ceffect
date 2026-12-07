// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <cstring>
#include <string>

#include "include/cef_version_info.h"

void
BindCefVersionInfo(py::module_& m)
{
    CefPyClass<cef_version_info_t>(m, "cef_version_info_t")
        .def(py::init<>())
        .def_readwrite("size",                 &cef_version_info_t::size)
        .def_readwrite("cef_version_major",    &cef_version_info_t::cef_version_major)
        .def_readwrite("cef_version_minor",    &cef_version_info_t::cef_version_minor)
        .def_readwrite("cef_version_patch",    &cef_version_info_t::cef_version_patch)
        .def_readwrite("cef_commit_number",    &cef_version_info_t::cef_commit_number)
        .def_readwrite("chrome_version_major", &cef_version_info_t::chrome_version_major)
        .def_readwrite("chrome_version_minor", &cef_version_info_t::chrome_version_minor)
        .def_readwrite("chrome_version_build", &cef_version_info_t::chrome_version_build)
        .def_readwrite("chrome_version_patch", &cef_version_info_t::chrome_version_patch)
        .def_property(
            "sandbox_compat_hash",
            [](const cef_version_info_t& self)
            {
                return std::string(self.sandbox_compat_hash);
            },
            [](cef_version_info_t& self, const std::string& compat_hash)
            {
                std::strncpy(
                    self.sandbox_compat_hash,
                    compat_hash.c_str(),
                    sizeof(self.sandbox_compat_hash) - 1);
            });

    m.def("cef_version_info_all", &cef_version_info_all);
}
