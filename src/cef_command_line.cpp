#include "cef_python.h"

#include "include/cef_command_line.h"

void
BindCefCommandLine(py::module_& m)
{
    py::class_<CefCommandLine, CefRefPtr<CefCommandLine>>(m, "CefCommandLine")
        .def_static("CreateCommandLine",    &CefCommandLine::CreateCommandLine)
        .def_static("GetGlobalCommandLine", &CefCommandLine::GetGlobalCommandLine)
        .def("IsValid",                     &CefCommandLine::IsValid)
        .def("IsReadOnly",                  &CefCommandLine::IsReadOnly)
        .def("Copy",                        &CefCommandLine::Copy)
        .def("InitFromString",              &CefCommandLine::InitFromString)
        .def("Reset",                       &CefCommandLine::Reset)
        .def("GetArgv",                     OutParam(&CefCommandLine::GetArgv))
        .def("GetCommandLineString",        &CefCommandLine::GetCommandLineString)
        .def("GetProgram",                  &CefCommandLine::GetProgram)
        .def("SetProgram",                  &CefCommandLine::SetProgram)
        .def("HasSwitches",                 &CefCommandLine::HasSwitches)
        .def("HasSwitch",                   &CefCommandLine::HasSwitch)
        .def("GetSwitchValue",              &CefCommandLine::GetSwitchValue)
        .def("GetSwitches",                 OutParam(&CefCommandLine::GetSwitches))
        .def("AppendSwitch",                &CefCommandLine::AppendSwitch)
        .def("AppendSwitchWithValue",       &CefCommandLine::AppendSwitchWithValue)
        .def("RemoveSwitch",                &CefCommandLine::RemoveSwitch)
        .def("HasArguments",                &CefCommandLine::HasArguments)
        .def("GetArguments",                OutParam(&CefCommandLine::GetArguments))
        .def("AppendArgument",              &CefCommandLine::AppendArgument)
        .def("PrependWrapper",              &CefCommandLine::PrependWrapper);
}
