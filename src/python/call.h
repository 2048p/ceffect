// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <exception>
#include <optional>
#include <type_traits>
#include <utility>

namespace py = pybind11;

template <class Return>
using CefPyResult = std::conditional_t<std::is_void_v<Return>, void, std::optional<Return>>;

// An exception can't go back through CEF, it's reported as unraisable and nothing comes back.
template <class Return = void, class... Args>
CefPyResult<Return>
CefPyCall(py::handle function, const char* name, Args&&... args)
{
    try
    {
        if constexpr (std::is_void_v<Return>)
            function(std::forward<Args>(args)...);
        else
            return function(std::forward<Args>(args)...).template cast<Return>();
    }
    catch (py::error_already_set& error)
    {
        error.discard_as_unraisable(name);
    }
    catch (const std::exception& error)
    {
        PyErr_SetString(PyExc_RuntimeError, error.what());
        PyErr_WriteUnraisable(py::str(name).ptr());
    }

    if constexpr (!std::is_void_v<Return>)
        return std::nullopt;
}
