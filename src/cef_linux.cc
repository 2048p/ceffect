// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <cstring>
#include <vector>

#include "include/internal/cef_linux.h"

// CEF keeps argv for the life of the process, the copy is never freed.
static CefMainArgs
CreateMainArgs(int argc, const std::vector<std::string>& argv)
{
    if (argc < 0)
        throw py::value_error("argc is out of argv's range");

    if (static_cast<size_t>(argc) > argv.size())
        throw py::value_error("argc is out of argv's range");

    char** argv_copy = new char*[argv.size() + 1]();

    for (size_t i = 0; i < argv.size(); ++i)
        argv_copy[i] = strdup(argv[i].c_str());

    return CefMainArgs(argc, argv_copy);
}

// X11's windows are numbers, None is kNullWindowHandle.
static void
SetAsChild(CefWindowInfo&                 self,
           std::optional<CefWindowHandle> parent,
           const CefRect&                 bounds)
{
    self.SetAsChild(parent.value_or(kNullWindowHandle), bounds);
}

static void
SetAsWindowless(CefWindowInfo& self, std::optional<CefWindowHandle> parent)
{
    self.SetAsWindowless(parent.value_or(kNullWindowHandle));
}

void
BindCefLinux(py::module_& m)
{
    CefPyClass<CefMainArgs>(m, "CefMainArgs")
        .def(py::init<>())
        .def(py::init(&CreateMainArgs))
        .def_property_readonly("argc", [](const CefMainArgs& self) { return self.argc; })
        .def_property_readonly("argv", [](const CefMainArgs& self)
        {
            return std::vector<std::string>(self.argv, self.argv + self.argc);
        });

    CefPyClass<CefWindowInfo>(m, "CefWindowInfo")
        .def(py::init<>())
        .def_string          ("window_name",                  &CefWindowInfo::window_name)
        .def_wrapped<CefRect>("bounds",                       &CefWindowInfo::bounds)
        .def_readwrite       ("parent_window",                &CefWindowInfo::parent_window)
        .def_readwrite       ("windowless_rendering_enabled", &CefWindowInfo::windowless_rendering_enabled)
        .def_readwrite       ("shared_texture_enabled",       &CefWindowInfo::shared_texture_enabled)
        .def_readwrite       ("external_begin_frame_enabled", &CefWindowInfo::external_begin_frame_enabled)
        .def_readwrite       ("window",                       &CefWindowInfo::window)
        .def_readwrite       ("runtime_style",                &CefWindowInfo::runtime_style)
        .def("SetAsChild",                                    &SetAsChild)
        .def("SetAsWindowless",                               &SetAsWindowless);
}
