// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/main_script.h"

#include <pybind11/pybind11.h>

#include <cstdint>
#include <string>

#include "include/base/cef_build.h"
#include "include/cef_api_hash.h"

#if defined(OS_WIN)
#include <windows.h>
#else
#include <dlfcn.h>
#include <stdlib.h>
#endif

namespace py = pybind11;

using String = std::filesystem::path::string_type;

static String
GetMainScript()
{
    py::object main = py::module_::import("__main__");

    if (!py::hasattr(main, "__file__"))
        return {};

    py::object spec = py::getattr(main, "__spec__", py::none());

    if (spec.is_none())
        return std::filesystem::absolute(main.attr("__file__").cast<String>()).native();

    return std::filesystem::path("-m ").native() + spec.attr("name").cast<String>();
}

String
CefPyGetSubprocessPath()
{
    std::filesystem::path module = py::module_::import("cef._cef").attr("__file__").cast<String>();

#if defined(OS_WIN)
    return module.replace_filename("cef_subprocess.exe").native();
#else
    return module.replace_filename("cef_subprocess").native();
#endif
}

void
CefPyExportMainScript()
{
#if !defined(OS_WIN)
    // Windows gets --libcef-path from CEF.
    Dl_info libcef;
    dladdr(reinterpret_cast<void*>(&cef_api_hash), &libcef);

    setenv("CEFFECT_LIBCEF", std::filesystem::absolute(libcef.dli_fname).c_str(), 1);
#endif

    String script = GetMainScript();

    if (script.empty())
        return;

    String executable = py::module_::import("sys").attr("executable").cast<String>();

#if defined(OS_WIN)
    HMODULE python = nullptr;
    GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                       reinterpret_cast<LPCWSTR>(&Py_IsInitialized), &python);

    std::wstring dll(32768, L'\0');
    dll.resize(GetModuleFileNameW(python, dll.data(), static_cast<DWORD>(dll.size())));

    SetEnvironmentVariableW(L"CEFFECT_SUBPROCESS", (dll + L"|" + executable + L"|" + script).c_str());

    std::uintptr_t error = reinterpret_cast<std::uintptr_t>(GetStdHandle(STD_ERROR_HANDLE));

    SetEnvironmentVariableW(L"CEFFECT_STDERR", (std::to_wstring(GetCurrentProcessId()) + L"|" + std::to_wstring(error)).c_str());
#else
    setenv("CEFFECT_SUBPROCESS", (executable + "|" + script).c_str(), 1);
#endif
}
