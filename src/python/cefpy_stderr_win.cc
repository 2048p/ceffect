// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_stderr.h"

#include <windows.h>

#include <fcntl.h>
#include <io.h>

#include <string>
#include <vector>

#include "subprocess/cefpy_environment_win.h"

namespace py = pybind11;

// The browser process's |browser_handle| as one of this process, nullptr when
// it can't be.
static HANDLE
DuplicateBrowserHandle(DWORD browser_process_id, HANDLE browser_handle)
{
    HANDLE browser_process = OpenProcess(
        PROCESS_DUP_HANDLE,
        FALSE,
        browser_process_id);

    if (!browser_process)
        return nullptr;

    HANDLE duplicated_handle = nullptr;

    DuplicateHandle(
        browser_process,
        browser_handle,
        GetCurrentProcess(),
        &duplicated_handle,
        0,
        FALSE,
        DUPLICATE_SAME_ACCESS);
    CloseHandle(browser_process);

    return duplicated_handle;
}

py::object
CefPyGetBrowserStderr()
{
    std::vector<std::wstring> stderr_fields = Split(
        GetEnvironment(kStderrVariable),
        L'|');

    if (stderr_fields.size() != 2)
        return py::none();

    HANDLE stderr_handle = DuplicateBrowserHandle(
        std::stoul(stderr_fields[0]),
        reinterpret_cast<HANDLE>(std::stoull(stderr_fields[1])));

    if (!stderr_handle)
        return py::none();

    int stderr_descriptor = _open_osfhandle(
        reinterpret_cast<intptr_t>(stderr_handle),
        _O_WRONLY);

    if (stderr_descriptor < 0)
    {
        CloseHandle(stderr_handle);
        return py::none();
    }

    return py::module_::import("io").attr("open")(
        stderr_descriptor,
        "w",
        py::arg("encoding")  = "utf-8",
        py::arg("errors")    = "backslashreplace",
        py::arg("buffering") = 1);
}
