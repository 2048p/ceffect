// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

// A subprocess has no stderr of its own: Windows writes to the browser process's, the rest goes to CEF's log.
void
CefPyRedirectStderr(pybind11::module_& m);
