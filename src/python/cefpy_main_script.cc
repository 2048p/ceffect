// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_main_script.h"

#include <pybind11/pybind11.h>

namespace py = pybind11;

using String = std::filesystem::path::string_type;

String
CefPyGetMainScript()
{
    py::object main_module = py::module_::import("__main__");

    if (!py::hasattr(main_module, "__file__"))
        return {};

    py::object main_spec = py::getattr(main_module, "__spec__", py::none());

    if (main_spec.is_none())
        return std::filesystem::absolute(
                   main_module.attr("__file__").cast<String>())
            .native();

    return std::filesystem::path("-m ").native() + main_spec.attr("name").cast<String>();
}
