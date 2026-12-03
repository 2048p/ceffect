// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include <unistd.h>

#include <cstdlib>
#include <string>
#include <vector>

#include "include/cef_app.h"

// C++ runs the same main() in every process, here that's the script that started
// the browser process. CefSettings() tells which one and which Python runs it as
// "<executable>|<script>" or "<executable>|-m <module>", see cef_types.cpp. That
// Python replaces this process, CEF's arguments go after the script's name.
int
main(int argc, char* argv[])
{
    const char* python = std::getenv("CEFFECT_SUBPROCESS");

    if (!python)
    {
        CefMainArgs main_args(argc, argv);

        return CefExecuteProcess(main_args, nullptr, nullptr);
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
