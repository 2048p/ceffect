// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/main_script.h"

#include <pybind11/pybind11.h>

#include <windows.h>

#include <cstdint>
#include <string>

#include "subprocess/shared_environment_win.h"

namespace py = pybind11;

using String = std::filesystem::path::string_type;

String
CefPyGetSubprocessPath()
{
    std::filesystem::path module    = py::module_::import("cef._cef").attr("__file__").cast<String>();
    std::filesystem::path bootstrap = module.replace_filename("bootstrap.exe");

    String executable(32768, L'\0');
    executable.resize(GetModuleFileNameW(nullptr, executable.data(), static_cast<DWORD>(executable.size())));

    // Run by bootstrap.exe already, CEF launches it again like it does a C++ app built with the sandbox.
    std::error_code error;

    if (std::filesystem::equivalent(executable, bootstrap, error))
        return {};

    // bootstrap.exe under ceffect.dll's name, launched by python.exe it gets no --module to find the DLL by.
    return module.replace_filename("ceffect.exe").native();
}

static void
ExportPython()
{
    String script = CefPyGetMainScript();

    if (script.empty())
        return;

    String  executable = py::module_::import("sys").attr("executable").cast<String>();
    HMODULE python     = nullptr;

    GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                       reinterpret_cast<LPCWSTR>(&Py_IsInitialized), &python);

    std::wstring dll(32768, L'\0');
    dll.resize(GetModuleFileNameW(python, dll.data(), static_cast<DWORD>(dll.size())));

    // Python's sys.path[0], bootstrap.exe runs in its own directory.
    std::filesystem::path directory = script.starts_with(L"-m ") ? std::filesystem::current_path()
                                                                 : std::filesystem::path(script).parent_path();
    std::wstring          value     = dll + L"|" + executable + L"|" + directory.native() + L"|" + script;

    SetEnvironmentVariableW(L"CEFFECT_SUBPROCESS", value.c_str());
}

// Kept open until this process exits, the file goes with it.
static void
ShareEnvironment()
{
    static HANDLE file = CreateFileW(GetSharedEnvironmentPath(GetCurrentProcessId()).c_str(), GENERIC_WRITE,
                                     FILE_SHARE_READ | FILE_SHARE_DELETE, nullptr, CREATE_ALWAYS,
                                     FILE_ATTRIBUTE_TEMPORARY | FILE_FLAG_DELETE_ON_CLOSE, nullptr);

    std::wstring environment;

    for (const wchar_t* name : {L"CEFFECT_BOOTSTRAP", L"CEFFECT_SUBPROCESS", L"CEFFECT_STDERR"})
    {
        std::wstring value(32768, L'\0');
        value.resize(GetEnvironmentVariableW(name, value.data(), static_cast<DWORD>(value.size())));

        if (!value.empty())
            environment += name + (L"=" + value) + L'\0';
    }

    DWORD written = 0;

    SetFilePointer(file, 0, nullptr, FILE_BEGIN);
    WriteFile(file, environment.data(), static_cast<DWORD>(environment.size() * sizeof(wchar_t)), &written, nullptr);
    SetEndOfFile(file);
}

void
CefPyExportMainScript()
{
    // Where the subprocesses' stderr goes, they only get it from this process.
    std::wstring process = std::to_wstring(GetCurrentProcessId());
    std::wstring error   = std::to_wstring(reinterpret_cast<std::uintptr_t>(GetStdHandle(STD_ERROR_HANDLE)));

    SetEnvironmentVariableW(L"CEFFECT_STDERR", (process + L"|" + error).c_str());

    ExportPython();
    ShareEnvironment();
}
