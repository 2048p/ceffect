// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

// A subprocess has no stderr of its own: it writes to the browser
// process's, or else to CEF's log.
void
CefPyRedirectStderr(pybind11::module_& m);

// The browser process's stderr, None where the subprocess already has it.
pybind11::object
CefPyGetBrowserStderr();
