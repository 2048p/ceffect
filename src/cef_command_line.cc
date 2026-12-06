// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_command_line.h"

static void
InitFromArgv(CefCommandLine& self, int argc, const std::vector<std::string>& argv)
{
    if (argc < 0 || static_cast<size_t>(argc) > argv.size())
        throw py::value_error("argc is out of argv's range");

    std::vector<const char*> pointers;

    for (const std::string& argument : argv)
        pointers.push_back(argument.c_str());

    self.InitFromArgv(argc, pointers.data());
}

void
BindCefCommandLine(py::module_& m)
{
    py::class_<CefCommandLine, CefRefPtr<CefCommandLine>>(m, "CefCommandLine")
        .def_static("CreateCommandLine",    &CefCommandLine::CreateCommandLine)
        .def_static("GetGlobalCommandLine", &CefCommandLine::GetGlobalCommandLine)
        .def("IsValid",                     &CefCommandLine::IsValid)
        .def("IsReadOnly",                  &CefCommandLine::IsReadOnly)
        .def("Copy",                        &CefCommandLine::Copy)
        .def("InitFromArgv",
            [](CefCommandLine& self, int argc, const std::vector<std::string>& argv) {
                if (argc < 0 || static_cast<size_t>(argc) > argv.size())
                    throw py::value_error("argc is out of argv's range");

                std::vector<const char*> pointers;

                for (const std::string& argument : argv)
                    pointers.push_back(argument.c_str());

                self.InitFromArgv(argc, pointers.data());
            })
        .def("InitFromString",              &CefCommandLine::InitFromString)
        .def("Reset",                       &CefCommandLine::Reset)
        .def("GetArgv",                     CefPyWrap(&CefCommandLine::GetArgv))
        .def("GetCommandLineString",        &CefCommandLine::GetCommandLineString)
        .def("GetProgram",                  &CefCommandLine::GetProgram)
        .def("SetProgram",                  &CefCommandLine::SetProgram)
        .def("HasSwitches",                 &CefCommandLine::HasSwitches)
        .def("HasSwitch",                   &CefCommandLine::HasSwitch)
        .def("GetSwitchValue",              &CefCommandLine::GetSwitchValue)
        .def("GetSwitches",                 CefPyWrap(&CefCommandLine::GetSwitches))
        .def("AppendSwitch",                &CefCommandLine::AppendSwitch)
        .def("AppendSwitchWithValue",       &CefCommandLine::AppendSwitchWithValue)
        .def("RemoveSwitch",                &CefCommandLine::RemoveSwitch)
        .def("HasArguments",                &CefCommandLine::HasArguments)
        .def("GetArguments",                CefPyWrap(&CefCommandLine::GetArguments))
        .def("AppendArgument",              &CefCommandLine::AppendArgument)
        .def("PrependWrapper",              &CefCommandLine::PrependWrapper);
}
