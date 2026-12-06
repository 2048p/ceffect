// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

// What the browser process tells cef_subprocess, CEF only gives it its
// command line. The Python's executable and what it runs, a script or
// "-m <module>", separated by |.
constexpr char kLibcefVariable[]     = "CEFFECT_LIBCEF";
constexpr char kSubprocessVariable[] = "CEFFECT_SUBPROCESS";
