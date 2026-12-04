// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <filesystem>

// cef_subprocess, next to this module. CEF would launch python.exe for its subprocesses.
std::filesystem::path::string_type
CefPyGetSubprocessPath();

// Tells cef_subprocess which Python runs the main script there again, like C++ runs the same executable.
void
CefPyExportMainScript();

// What __main__ runs: its absolute path, "-m <module>" for a module, nothing in an interactive Python.
std::filesystem::path::string_type
CefPyGetMainScript();
