// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "subprocess.h"

#include <windows.h>

#include <Python.h>

#include <string>
#include <vector>

void*
LoadLibcef()
{
    std::wstring_view argument = L"--libcef-path=";
    const wchar_t*    path     = nullptr;

    for (int i = 1; i < __argc; ++i)
    {
        if (std::wstring_view(__wargv[i]).starts_with(argument))
            path = __wargv[i] + argument.size();
    }

    return path ? LoadLibraryExW(path, nullptr, LOAD_WITH_ALTERED_SEARCH_PATH) : LoadLibraryW(L"libcef.dll");
}

void*
GetLibcefFunction(void* libcef, const char* name)
{
    return reinterpret_cast<void*>(GetProcAddress(static_cast<HMODULE>(libcef), name));
}

static int
RunMainScript(const std::wstring& python)
{
    size_t       first      = python.find(L'|');
    size_t       second     = python.find(L'|', first + 1);
    std::wstring executable = python.substr(first + 1, second - first - 1);
    std::wstring script     = python.substr(second + 1);

    // Loaded by its full path so the delay load finds it.
    if (!LoadLibraryExW(python.substr(0, first).c_str(), nullptr, LOAD_WITH_ALTERED_SEARCH_PATH))
        return 1;

    PyConfig config;
    PyConfig_InitPythonConfig(&config);
    config.parse_argv = 0;

    // Without stdio faulthandler can't start, and neither can Python.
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

int APIENTRY
wWinMain(HINSTANCE instance, HINSTANCE, LPWSTR, int)
{
    std::wstring python(32768, L'\0');
    python.resize(GetEnvironmentVariableW(L"CEFFECT_SUBPROCESS", python.data(), static_cast<DWORD>(python.size())));

    if (python.empty())
    {
        cef_main_args_t main_args{instance};
        return RunCefSubprocess(&main_args);
    }

    return RunMainScript(python);
}
