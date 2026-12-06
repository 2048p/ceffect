// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <filesystem>

// What CEF launches for its subprocesses, next to this module, it would
// launch python.exe otherwise. On Windows it's CEF's bootstrap.exe named
// ceffect.exe, it runs ceffect.dll.
std::filesystem::path::string_type
CefPyGetSubprocessPath();

// Tells the subprocesses which Python runs the main script there again,
// like C++ runs the same executable, and where their stderr goes.
void
CefPyExportMainScript();

// What __main__ runs: its absolute path, "-m <module>" for a module,
// nothing in an interactive Python.
std::filesystem::path::string_type
CefPyGetMainScript();
