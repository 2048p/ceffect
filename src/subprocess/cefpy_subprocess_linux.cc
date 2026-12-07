// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy_subprocess.h"

#include <dlfcn.h>
#include <unistd.h>

#include <cstdlib>
#include <string>
#include <vector>

#include "include/base/cef_compiler_specific.h"
#include "cefpy_environment_linux.h"

void*
LoadLibcef()
{
    const char* libcef_path = std::getenv(kLibcefVariable);

    if (!libcef_path)
        return nullptr;

    return dlopen(libcef_path, RTLD_NOW);
}

void*
GetLibcefFunction(void* libcef, const char* name)
{
    return dlsym(libcef, name);
}

static int
RunMainScript(const std::string& subprocess_python, int argc, char* argv[])
{
    size_t             separator_index   = subprocess_python.find('|');
    std::string        python_executable = subprocess_python.substr(0, separator_index);
    std::string        main_script       = subprocess_python.substr(separator_index + 1);
    std::string        module_flag       = "-m";
    std::vector<char*> python_argv{python_executable.data()};

    if (main_script.starts_with("-m "))
    {
        main_script.erase(0, 3);
        python_argv.push_back(module_flag.data());
    }

    python_argv.push_back(main_script.data());
    python_argv.insert(python_argv.end(), argv + 1, argv + argc);
    python_argv.push_back(nullptr);

    execv(python_executable.c_str(), python_argv.data());

    return 1;
}

// Like RunCefSubprocess, the zygote's children return through here.
NO_STACK_PROTECTOR int
main(int argc, char* argv[])
{
    if (const char* subprocess_python = std::getenv(kSubprocessVariable))
        return RunMainScript(subprocess_python, argc, argv);

    cef_main_args_t main_args{argc, argv};

    return RunCefSubprocess(&main_args, nullptr);
}
