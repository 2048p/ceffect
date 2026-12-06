// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include "include/capi/cef_app_capi.h"

// libcef, found the way each OS finds it.
void*
LoadLibcef();

void*
GetLibcefFunction(void* libcef, const char* name);

// CEF's own subprocess, through libcef's C API like CefExecuteProcess.
int
RunCefSubprocess(cef_main_args_t* main_args, void* windows_sandbox_info);
