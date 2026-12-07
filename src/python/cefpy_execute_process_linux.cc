// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include <Python.h>

#include "python/cefpy_execute_process.h"

#include <unistd.h>

#include <cstdint>

static std::uintptr_t
GetStackCanary()
{
    std::uintptr_t stack_canary;

    asm volatile("mov %%fs:0x28, %0" : "=r"(stack_canary));

    return stack_canary;
}

[[noreturn]] static void
ExitChildProcess(int exit_code)
{
    for (const char* stream_name : {"stdout", "stderr"})
    {
        PyObject* stream = PySys_GetObject(stream_name);

        if (!stream)
            continue;

        if (stream == Py_None)
            continue;

        Py_XDECREF(PyObject_CallMethod(stream, "flush", nullptr));
        PyErr_Clear();
    }

    _exit(exit_code);
}

// The zygote and its children can come back with a stack canary of their
// own, Python's frames would fail their check on return.
NO_STACK_PROTECTOR int
CefPyExecuteProcess(const CefMainArgs&  args,
                    CefRefPtr<CefApp>   application,
                    void*               windows_sandbox_info)
{
    pid_t          calling_process = getpid();
    std::uintptr_t stack_canary    = GetStackCanary();
    int            exit_code;

    Py_BEGIN_ALLOW_THREADS
    exit_code = CefExecuteProcess(args, application, windows_sandbox_info);
    Py_END_ALLOW_THREADS

    if (getpid() != calling_process)
        ExitChildProcess(exit_code);

    if (GetStackCanary() != stack_canary)
        ExitChildProcess(exit_code);

    return exit_code;
}
