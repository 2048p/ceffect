// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/stderr.h"

#include <windows.h>

#include <fcntl.h>
#include <io.h>

#include <string>

namespace py = pybind11;

py::object
CefPyGetBrowserStderr()
{
    std::wstring value(64, L'\0');
    value.resize(GetEnvironmentVariableW(L"CEFFECT_STDERR", value.data(), static_cast<DWORD>(value.size())));

    size_t separator = value.find(L'|');

    if (separator == std::wstring::npos)
        return py::none();

    HANDLE browser   = OpenProcess(PROCESS_DUP_HANDLE, FALSE, std::stoul(value.substr(0, separator)));
    HANDLE source    = reinterpret_cast<HANDLE>(std::stoull(value.substr(separator + 1)));
    HANDLE duplicate = nullptr;

    if (!browser)
        return py::none();

    BOOL duplicated = DuplicateHandle(browser, source, GetCurrentProcess(), &duplicate, 0, FALSE, DUPLICATE_SAME_ACCESS);
    CloseHandle(browser);

    int descriptor = duplicated ? _open_osfhandle(reinterpret_cast<intptr_t>(duplicate), _O_WRONLY) : -1;

    if (descriptor < 0)
    {
        if (duplicated)
            CloseHandle(duplicate);

        return py::none();
    }

    return py::module_::import("io").attr("open")(descriptor, "w", py::arg("encoding") = "utf-8",
                                                  py::arg("errors") = "backslashreplace", py::arg("buffering") = 1);
}
