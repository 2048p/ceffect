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
