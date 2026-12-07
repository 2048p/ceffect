// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_stderr.h"

namespace py = pybind11;

// execv keeps the browser process's stderr.
py::object
CefPyGetBrowserStderr()
{
    return py::none();
}
