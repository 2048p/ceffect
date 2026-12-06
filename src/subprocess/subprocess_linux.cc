// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "subprocess.h"

#include <dlfcn.h>
#include <unistd.h>

#include <cstdlib>
#include <string>
#include <vector>

#include "include/base/cef_compiler_specific.h"
#include "environment_linux.h"

void*
LoadLibcef()
{
    const char* path = std::getenv(kLibcefVariable);

    return path ? dlopen(path, RTLD_NOW) : nullptr;
}

void*
GetLibcefFunction(void* libcef, const char* name)
{
    return dlsym(libcef, name);
}

static int
RunMainScript(const std::string& python, int argc, char* argv[])
{
    size_t             separator  = python.find('|');
    std::string        executable = python.substr(0, separator);
    std::string        script     = python.substr(separator + 1);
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

// Like RunCefSubprocess, the zygote's children return through here.
NO_STACK_PROTECTOR int
main(int argc, char* argv[])
{
    const char* python = std::getenv(kSubprocessVariable);

    if (!python)
    {
        cef_main_args_t main_args{argc, argv};
        return RunCefSubprocess(&main_args, nullptr);
    }

    return RunMainScript(python, argc, argv);
}
