// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "subprocess.h"

#include "include/base/cef_compiler_specific.h"
#include "include/cef_api_hash.h"

// The zygote's children return through here with a stack canary of their own.
NO_STACK_PROTECTOR int
RunCefSubprocess(cef_main_args_t* main_args, void* windows_sandbox_info)
{
    void* libcef = LoadLibcef();

    if (!libcef)
        return 1;

    auto api_hash = reinterpret_cast<decltype(&cef_api_hash)>(
        GetLibcefFunction(libcef, "cef_api_hash"));

    auto execute_process = reinterpret_cast<decltype(&cef_execute_process)>(
        GetLibcefFunction(libcef, "cef_execute_process"));

    api_hash(CEF_API_VERSION, 0);

    return execute_process(main_args, nullptr, windows_sandbox_info);
}
