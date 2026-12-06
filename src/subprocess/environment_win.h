// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <windows.h>

#include <string>
#include <vector>

// What the browser process tells its subprocesses, CEF only gives them its command line. Bootstrap sets the first.
constexpr wchar_t kBootstrapVariable[]  = L"CEFFECT_BOOTSTRAP";
constexpr wchar_t kSubprocessVariable[] = L"CEFFECT_SUBPROCESS";
constexpr wchar_t kStderrVariable[]     = L"CEFFECT_STDERR";

// The browser process's Python: its DLL, executable, sys.path[0] and what it runs, a script or "-m <module>".
struct Python
{
    std::wstring dll;
    std::wstring executable;
    std::wstring directory;
    std::wstring main;
};

inline std::wstring
GetEnvironment(const wchar_t* name)
{
    std::wstring value(32768, L'\0');
    value.resize(GetEnvironmentVariableW(name, value.data(), static_cast<DWORD>(value.size())));
    return value;
}

inline std::vector<std::wstring>
Split(const std::wstring& value, wchar_t separator)
{
    std::vector<std::wstring> parts;
    size_t                    start = 0;

    for (size_t end = value.find(separator); end != std::wstring::npos; end = value.find(separator, start))
    {
        parts.push_back(value.substr(start, end - start));
        start = end + 1;
    }

    parts.push_back(value.substr(start));
    return parts;
}

// A variable's value holds its fields separated by |.
inline std::wstring
ToString(const Python& python)
{
    return python.dll + L"|" + python.executable + L"|" + python.directory + L"|" + python.main;
}

inline Python
GetPython(const wchar_t* variable)
{
    std::vector<std::wstring> fields = Split(GetEnvironment(variable), L'|');

    if (fields.size() != 4)
        return {};

    return {fields[0], fields[1], fields[2], fields[3]};
}

// Sandboxed processes only keep a few environment variables (Path, TEMP...), the browser process shares its
// CEFFECT_ ones in a file named after it. Deleted when it exits, crashed or not.
inline std::wstring
GetSharedEnvironmentPath(DWORD process)
{
    std::wstring directory(MAX_PATH + 1, L'\0');
    directory.resize(GetTempPathW(static_cast<DWORD>(directory.size()), directory.data()));
    return directory + L"ceffect-" + std::to_wstring(process);
}
