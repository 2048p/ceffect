// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_main_script.h"

#include <pybind11/pybind11.h>

#include <dlfcn.h>
#include <stdlib.h>

#include "include/cef_api_hash.h"
#include "subprocess/cefpy_environment_linux.h"

namespace py = pybind11;

using String = std::filesystem::path::string_type;

String
CefPyGetSubprocessPath()
{
    return std::filesystem::path(
               py::module_::import("cef._cef").attr("__file__").cast<String>())
        .replace_filename("cef_subprocess")
        .native();
}

void
CefPyExportMainScript()
{
    // Windows gets --libcef-path from CEF.
    Dl_info libcef;

    dladdr(reinterpret_cast<void*>(&cef_api_hash), &libcef);

    setenv(kLibcefVariable, std::filesystem::absolute(libcef.dli_fname).c_str(), 1);

    String main_script = CefPyGetMainScript();

    if (main_script.empty())
        return;

    setenv(
        kSubprocessVariable,
        (py::module_::import("sys").attr("executable").cast<String>() +
         "|" +
         main_script)
            .c_str(),
        1);
}
