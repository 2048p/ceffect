// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_main_script.h"

#include <pybind11/pybind11.h>

#include <windows.h>

#include <cstdint>
#include <format>
#include <string>

#include "subprocess/cefpy_environment_win.h"

namespace py = pybind11;

using String = std::filesystem::path::string_type;

static std::wstring
GetModulePath(HMODULE module_handle)
{
    std::wstring module_path(32768, L'\0');

    module_path.resize(GetModuleFileNameW(
        module_handle,
        module_path.data(),
        static_cast<DWORD>(module_path.size())));

    return module_path;
}

// The DLL of this Python, the one with Py_IsInitialized.
static std::wstring
GetPythonDll()
{
    HMODULE python_dll = nullptr;

    GetModuleHandleExW(
        GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS |
            GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
        reinterpret_cast<LPCWSTR>(&Py_IsInitialized),
        &python_dll);

    return GetModulePath(python_dll);
}

String
CefPyGetSubprocessPath()
{
    std::filesystem::path package_directory = std::filesystem::path(
        py::module_::import("cef._cef").attr("__file__").cast<String>())
        .parent_path();
    std::error_code       equivalent_error;

    // Run by bootstrap.exe already, CEF launches it again like it does a C++
    // app built with the sandbox.
    if (std::filesystem::equivalent(
            GetModulePath(nullptr),
            package_directory / "bootstrap.exe",
            equivalent_error))
        return {};

    // bootstrap.exe under ceffect.dll's name, launched by python.exe it gets
    // no --module to find the DLL by.
    return (package_directory / "ceffect.exe").native();
}

static void
ExportPython()
{
    String main_script = CefPyGetMainScript();

    if (main_script.empty())
        return;

    SetEnvironmentVariableW(
        kSubprocessVariable,
        ToString({
            GetPythonDll(),
            py::module_::import("sys").attr("executable").cast<String>(),
            // Python's sys.path[0], the executable runs in its own directory.
            main_script.starts_with(L"-m ")
                ? std::filesystem::current_path().native()
                : std::filesystem::path(main_script).parent_path().native(),
            main_script,
        }).c_str());
}

// Kept open until this process exits, the file goes with it.
static void
ShareEnvironment()
{
    static HANDLE environment_file = CreateFileW(
        GetSharedEnvironmentPath(GetCurrentProcessId()).c_str(),
        GENERIC_WRITE,
        FILE_SHARE_READ | FILE_SHARE_DELETE,
        nullptr,
        CREATE_ALWAYS,
        FILE_ATTRIBUTE_TEMPORARY | FILE_FLAG_DELETE_ON_CLOSE,
        nullptr);

    std::wstring environment;

    for (const wchar_t* variable_name :
         {kBootstrapVariable, kSubprocessVariable, kStderrVariable})
    {
        std::wstring variable_value = GetEnvironment(variable_name);

        if (variable_value.empty())
            continue;

        environment += variable_name + (L"=" + variable_value) + L'\0';
    }

    DWORD written_bytes = 0;

    SetFilePointer(environment_file, 0, nullptr, FILE_BEGIN);
    WriteFile(
        environment_file,
        environment.data(),
        static_cast<DWORD>(environment.size() * sizeof(wchar_t)),
        &written_bytes,
        nullptr);
    SetEndOfFile(environment_file);
}

void
CefPyExportMainScript()
{
    // Where the subprocesses' stderr goes, they only get it from this
    // process: its id and its stderr's handle, like "1234|560".
    SetEnvironmentVariableW(
        kStderrVariable,
        std::format(
            L"{}|{}",
            GetCurrentProcessId(),
            reinterpret_cast<std::uintptr_t>(GetStdHandle(STD_ERROR_HANDLE)))
            .c_str());

    ExportPython();
    ShareEnvironment();
}
