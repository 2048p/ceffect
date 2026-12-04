// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/main_script.h"

#include <pybind11/pybind11.h>

#include <windows.h>

#include <cstdint>
#include <string>

namespace py = pybind11;

using String = std::filesystem::path::string_type;

String
CefPyGetSubprocessPath()
{
    std::filesystem::path module = py::module_::import("cef._cef").attr("__file__").cast<String>();

    return module.replace_filename("cef_subprocess.exe").native();
}

void
CefPyExportMainScript()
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

    SetEnvironmentVariableW(L"CEFFECT_SUBPROCESS", (dll + L"|" + executable + L"|" + script).c_str());

    // Where the subprocesses' stderr goes, they only get it from this process.
    std::wstring process = std::to_wstring(GetCurrentProcessId());
    std::wstring error   = std::to_wstring(reinterpret_cast<std::uintptr_t>(GetStdHandle(STD_ERROR_HANDLE)));

    SetEnvironmentVariableW(L"CEFFECT_STDERR", (process + L"|" + error).c_str());
}
