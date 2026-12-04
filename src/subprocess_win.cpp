// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include <windows.h>

#include <Python.h>

#include <cstdlib>
#include <string>
#include <vector>

#include "include/cef_app.h"
#include "include/wrapper/cef_library_loader.h"

// C++ runs the same main() in every process, here that's the script that started
// the browser process. CefSettings() tells which one and which Python runs it as
// "<python dll>|<executable>|<script>" or "...|-m <module>", see cef_types.cpp.
int APIENTRY
wWinMain(HINSTANCE instance, HINSTANCE, LPWSTR, int)
{
    std::wstring python(32768, L'\0');
    python.resize(GetEnvironmentVariableW(L"CEFFECT_SUBPROCESS", python.data(), static_cast<DWORD>(python.size())));

    if (python.empty())
    {
        // libcef.dll is delay loaded, CEF gives its subprocesses the path.
        CefScopedLibraryLoader library;
        {
            cef::logging::ScopedEarlySupport logging({});

            if (!library.LoadInSubProcessAssert(nullptr))
                return 1;
        }

        CefMainArgs main_args(instance);

        return CefExecuteProcess(main_args, nullptr, nullptr);
    }

    size_t       first      = python.find(L'|');
    size_t       second     = python.find(L'|', first + 1);
    std::wstring executable = python.substr(first + 1, second - first - 1);
    std::wstring script     = python.substr(second + 1);

    // python3XX.dll is delay loaded, loading it by its full path first makes the
    // delay load find it, its own dependencies are next to it.
    if (!LoadLibraryExW(python.substr(0, first).c_str(), nullptr, LOAD_WITH_ALTERED_SEARCH_PATH))
        return 1;

    PyConfig config;
    PyConfig_InitPythonConfig(&config);
    config.parse_argv = 0;

    // Chromium only gives subprocesses stdio when logging to stderr, without it
    // faulthandler (dev mode turns it on) can't start and neither can Python.
    if (!GetStdHandle(STD_ERROR_HANDLE))
        config.faulthandler = 0;

    std::vector<wchar_t*> argv{script.data()};
    argv.insert(argv.end(), __wargv + 1, __wargv + __argc);

    PyConfig_SetString(&config, &config.executable, executable.c_str());

    if (script.starts_with(L"-m "))
        PyConfig_SetString(&config, &config.run_module, script.substr(3).c_str());
    else
        PyConfig_SetString(&config, &config.run_filename, script.c_str());
    PyConfig_SetArgv(&config, static_cast<Py_ssize_t>(argv.size()), argv.data());

    PyStatus status = Py_InitializeFromConfig(&config);
    PyConfig_Clear(&config);

    if (PyStatus_Exception(status))
        Py_ExitStatusException(status);

    return Py_RunMain();
}
