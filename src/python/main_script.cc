// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/main_script.h"

#include <pybind11/pybind11.h>

namespace py = pybind11;

using String = std::filesystem::path::string_type;

String
CefPyGetMainScript()
{
    py::object main = py::module_::import("__main__");

    if (!py::hasattr(main, "__file__"))
        return {};

    py::object spec = py::getattr(main, "__spec__", py::none());

    if (spec.is_none())
        return std::filesystem::absolute(main.attr("__file__").cast<String>()).native();

    return std::filesystem::path("-m ").native() + spec.attr("name").cast<String>();
}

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
