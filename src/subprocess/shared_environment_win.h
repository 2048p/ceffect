// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <windows.h>

#include <string>

// Sandboxed processes only keep a few environment variables (Path, TEMP...), the browser process shares its
// CEFFECT_ ones in a file named after it. Deleted when it exits, crashed or not.
inline std::wstring
GetSharedEnvironmentPath(DWORD process)
{
    std::wstring directory(MAX_PATH + 1, L'\0');
    directory.resize(GetTempPathW(static_cast<DWORD>(directory.size()), directory.data()));
    return directory + L"ceffect-" + std::to_wstring(process);
}
