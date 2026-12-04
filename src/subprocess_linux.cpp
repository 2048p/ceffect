// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include <dlfcn.h>
#include <unistd.h>

#include <cstdlib>
#include <string>
#include <vector>

#include "include/base/cef_compiler_specific.h"
#include "include/capi/cef_app_capi.h"
#include "include/cef_api_hash.h"

// C++ runs the same main() in every process, here that's the script that started
// the browser process. CefSettings() tells which one and which Python runs it as
// "<executable>|<script>" or "<executable>|-m <module>", see cef_types.cpp. That
// Python replaces this process, CEF's arguments go after the script's name.
// Without a script it's CEF's own subprocess, with the libcef.so the browser
// process loaded, calling it like libcef_dll_wrapper's CefExecuteProcess(). The
// zygote's children return through here with a stack canary of their own.
NO_STACK_PROTECTOR int
main(int argc, char* argv[])
{
    const char* python = std::getenv("CEFFECT_SUBPROCESS");

    if (!python)
    {
        const char* path   = std::getenv("CEFFECT_LIBCEF");
        void*       libcef = path ? dlopen(path, RTLD_NOW) : nullptr;

        if (!libcef)
            return 1;

        auto api_hash        = reinterpret_cast<decltype(&cef_api_hash)>(dlsym(libcef, "cef_api_hash"));
        auto execute_process = reinterpret_cast<decltype(&cef_execute_process)>(dlsym(libcef, "cef_execute_process"));

        api_hash(CEF_API_VERSION, 0);

        cef_main_args_t main_args{argc, argv};

        return execute_process(&main_args, nullptr, nullptr);
    }

    std::string        value      = python;
    size_t             separator  = value.find('|');
    std::string        executable = value.substr(0, separator);
    std::string        script     = value.substr(separator + 1);
    std::string        module     = "-m";
    std::vector<char*> args{executable.data()};

    if (script.starts_with("-m "))
    {
        script.erase(0, 3);
        args.push_back(module.data());
    }

    args.push_back(script.data());
    args.insert(args.end(), argv + 1, argv + argc);
    args.push_back(nullptr);

    execv(executable.c_str(), args.data());

    return 1;
}
