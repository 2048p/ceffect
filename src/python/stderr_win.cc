// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/stderr.h"

#include <windows.h>

#include <fcntl.h>
#include <io.h>

#include <string>
#include <vector>

#include "subprocess/environment_win.h"

namespace py = pybind11;

// The browser process's |handle| as one of this process, nullptr when it can't be.
static HANDLE
DuplicateBrowserHandle(DWORD browser, HANDLE handle)
{
    HANDLE process   = OpenProcess(PROCESS_DUP_HANDLE, FALSE, browser);
    HANDLE duplicate = nullptr;

    if (!process)
        return nullptr;

    DuplicateHandle(
        process,
        handle,
        GetCurrentProcess(),
        &duplicate,
        0,
        FALSE,
        DUPLICATE_SAME_ACCESS);
    CloseHandle(process);
    return duplicate;
}

py::object
CefPyGetBrowserStderr()
{
    std::vector<std::wstring> fields = Split(GetEnvironment(kStderrVariable), L'|');

    if (fields.size() != 2)
        return py::none();

    HANDLE handle = DuplicateBrowserHandle(
        std::stoul(fields[0]),
        reinterpret_cast<HANDLE>(std::stoull(fields[1])));

    if (!handle)
        return py::none();

    int descriptor = _open_osfhandle(reinterpret_cast<intptr_t>(handle), _O_WRONLY);

    if (descriptor < 0)
    {
        CloseHandle(handle);
        return py::none();
    }

    return py::module_::import("io").attr("open")(
        descriptor,
        "w",
        py::arg("encoding")  = "utf-8",
        py::arg("errors")    = "backslashreplace",
        py::arg("buffering") = 1);
}
