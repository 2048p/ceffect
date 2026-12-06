// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include "include/cef_app.h"

// CefExecuteProcess, ending the zygote's children before they return into Python.
int
CefPyExecuteProcess(const CefMainArgs&  args,
                    CefRefPtr<CefApp>   application,
                    void*               windows_sandbox_info);
