// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <windows.h>

#include <ranges>
#include <string>
#include <vector>

// What the browser process tells its subprocesses, CEF only gives them its
// command line. Bootstrap sets the first.
constexpr wchar_t kBootstrapVariable[]  = L"CEFFECT_BOOTSTRAP";
constexpr wchar_t kSubprocessVariable[] = L"CEFFECT_SUBPROCESS";
constexpr wchar_t kStderrVariable[]     = L"CEFFECT_STDERR";

// The browser process's Python: its DLL, executable, sys.path[0] and what it
// runs, a script or "-m <module>".
struct Python
{
    std::wstring dll;
    std::wstring executable;
    std::wstring directory;
    std::wstring main;
};

inline std::wstring
GetEnvironment(const wchar_t* variable_name)
{
    std::wstring variable_value(32768, L'\0');

    variable_value.resize(GetEnvironmentVariableW(
        variable_name,
        variable_value.data(),
        static_cast<DWORD>(variable_value.size())));

    return variable_value;
}

inline std::vector<std::wstring>
Split(const std::wstring& joined, wchar_t separator)
{
    std::vector<std::wstring> parts;

    for (auto part : std::views::split(joined, separator))
        parts.emplace_back(part.begin(), part.end());

    return parts;
}

// A variable's value holds its fields separated by |.
inline std::wstring
ToString(const Python& browser_python)
{
    return browser_python.dll + L"|" +
           browser_python.executable + L"|" +
           browser_python.directory + L"|" +
           browser_python.main;
}

inline Python
GetPython(const wchar_t* variable_name)
{
    std::vector<std::wstring> fields = Split(
        GetEnvironment(variable_name),
        L'|');

    if (fields.size() != 4)
        return {};

    return {fields[0], fields[1], fields[2], fields[3]};
}

// Sandboxed processes only keep a few environment variables (Path, TEMP...),
// the browser process shares its CEFFECT_ ones in a file named after it.
// Deleted when it exits, crashed or not.
inline std::wstring
GetSharedEnvironmentPath(DWORD process_id)
{
    std::wstring temp_directory(MAX_PATH + 1, L'\0');

    temp_directory.resize(GetTempPathW(
        static_cast<DWORD>(temp_directory.size()),
        temp_directory.data()));

    return temp_directory + L"ceffect-" + std::to_wstring(process_id);
}
