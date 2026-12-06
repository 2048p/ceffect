// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include <Python.h>

#include "python/execute_process.h"

#include <unistd.h>

#include <cstdint>

static std::uintptr_t
GetStackCanary()
{
    std::uintptr_t canary;
    asm volatile("mov %%fs:0x28, %0" : "=r"(canary));
    return canary;
}

static void
FlushPythonStreams()
{
    for (const char* name : {"stdout", "stderr"})
    {
        PyObject* stream = PySys_GetObject(name);

        if (!stream || stream == Py_None)
            continue;

        PyObject* result = PyObject_CallMethod(stream, "flush", nullptr);

        if (result)
            Py_DECREF(result);
        else
            PyErr_Clear();
    }
}

// The zygote and its children can come back with a stack canary of their own, Python's frames
// would fail their check on return.
NO_STACK_PROTECTOR int
CefPyExecuteProcess(const CefMainArgs& args, CefRefPtr<CefApp> application, void* windows_sandbox_info)
{
    pid_t          process = getpid();
    std::uintptr_t canary  = GetStackCanary();
    int            exit_code;

    Py_BEGIN_ALLOW_THREADS
    exit_code = CefExecuteProcess(args, application, windows_sandbox_info);
    Py_END_ALLOW_THREADS

    if (getpid() != process || GetStackCanary() != canary)
    {
        FlushPythonStreams();
        _exit(exit_code);
    }

    return exit_code;
}
