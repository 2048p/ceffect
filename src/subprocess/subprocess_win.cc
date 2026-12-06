// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "subprocess.h"

#include <windows.h>
#include <bcrypt.h>
#include <shellapi.h>
#include <winternl.h>

#include <Python.h>

#include <memory>
#include <string>
#include <vector>

#include "include/cef_sandbox_win.h"
#include "environment_win.h"

struct PyObjectDeleter
{
    void
    operator()(PyObject* object) const
    {
        Py_DECREF(object);
    }
};

// A reference to a Python object, released when it goes out of scope.
using ScopedPyObject = std::unique_ptr<PyObject, PyObjectDeleter>;

// The process that launched this one, the browser process.
static DWORD
GetParentProcessId()
{
    PROCESS_BASIC_INFORMATION information{};
    NtQueryInformationProcess(GetCurrentProcess(), ProcessBasicInformation, &information, sizeof(information), nullptr);
    return static_cast<DWORD>(reinterpret_cast<ULONG_PTR>(information.Reserved3));
}

static std::wstring
ReadSharedEnvironment(DWORD browser)
{
    HANDLE file = CreateFileW(GetSharedEnvironmentPath(browser).c_str(), GENERIC_READ,
                              FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, nullptr, OPEN_EXISTING, 0, nullptr);

    if (file == INVALID_HANDLE_VALUE)
        return {};

    std::wstring environment(65536, L'\0');
    DWORD        read = 0;

    ReadFile(file, environment.data(), static_cast<DWORD>(environment.size() * sizeof(wchar_t)), &read, nullptr);
    CloseHandle(file);
    environment.resize(read / sizeof(wchar_t));
    return environment;
}

// Sandboxed processes get them from the browser process, it launches them. Each is name=value, ending in \0.
static void
LoadSharedEnvironment()
{
    for (const std::wstring& variable : Split(ReadSharedEnvironment(GetParentProcessId()), L'\0'))
    {
        size_t separator = variable.find(L'=');

        if (separator != std::wstring::npos)
            SetEnvironmentVariableW(variable.substr(0, separator).c_str(), variable.c_str() + separator + 1);
    }
}

// The executable's, this DLL has no __wargv of its own.
static std::vector<std::wstring>
GetArguments()
{
    int     count     = 0;
    LPWSTR* arguments = CommandLineToArgvW(GetCommandLineW(), &count);

    std::vector<std::wstring> result(arguments, arguments + count);
    LocalFree(arguments);
    return result;
}

void*
LoadLibcef()
{
    std::wstring_view argument = L"--libcef-path=";
    std::wstring      path;

    for (const std::wstring& value : GetArguments())
    {
        if (value.starts_with(argument))
            path = value.substr(argument.size());
    }

    return path.empty() ? LoadLibraryW(L"libcef.dll") : LoadLibraryExW(path.c_str(), nullptr, LOAD_WITH_ALTERED_SEARCH_PATH);
}

void*
GetLibcefFunction(void* libcef, const char* name)
{
    return reinterpret_cast<void*>(GetProcAddress(static_cast<HMODULE>(libcef), name));
}

// This process's arguments with "main" first, like python.exe gets them.
static std::vector<std::wstring>
GetPythonArguments(const Python& python)
{
    std::vector<std::wstring> arguments = GetArguments();
    arguments[0] = python.main;

#if PY_VERSION_HEX < 0x030B0000
    // 3.10 has no safe_path, its Py_RunMain puts the directory of argv[0] in sys.path[0].
    if (python.main.starts_with(L"-m "))
        arguments[0] = python.directory + L"\\" + python.main;
#endif

    return arguments;
}

// The browser process's sys.path[0], Python would find it from the executable's directory otherwise.
static bool
InsertDirectory(const std::wstring& directory)
{
    PyObject* path     = PyUnicode_FromWideChar(directory.c_str(), -1);
    bool      inserted = path && PyList_Insert(PySys_GetObject("path"), 0, path) == 0;

    Py_XDECREF(path);
    return inserted;
}

// Loaded by its full path so the delay load finds it, Py_RunMain runs "main" when |run_main| is set.
static bool
StartPython(const Python& python, bool run_main)
{
    if (!LoadLibraryExW(python.dll.c_str(), nullptr, LOAD_WITH_ALTERED_SEARCH_PATH))
        return false;

    PyConfig config;
    PyConfig_InitPythonConfig(&config);
    config.parse_argv = 0;

    // Without stdio faulthandler can't start, and neither can Python.
    if (!GetStdHandle(STD_ERROR_HANDLE))
        config.faulthandler = 0;

#if PY_VERSION_HEX >= 0x030B0000
    config.safe_path = 1;
#else
    // 3.10 seeds its hashes with CryptGenRandom, which fails in the sandboxed processes and Python can't start.
    config.use_hash_seed = 1;
    BCryptGenRandom(nullptr, reinterpret_cast<PUCHAR>(&config.hash_seed), sizeof(config.hash_seed),
                    BCRYPT_USE_SYSTEM_PREFERRED_RNG);
#endif

    for (const std::wstring& argument : GetPythonArguments(python))
        PyWideStringList_Append(&config.argv, argument.c_str());

    PyConfig_SetString(&config, &config.executable, python.executable.c_str());

    if (run_main && python.main.starts_with(L"-m "))
        PyConfig_SetString(&config, &config.run_module, python.main.substr(3).c_str());
    else if (run_main)
        PyConfig_SetString(&config, &config.run_filename, python.main.c_str());

    PyStatus status = Py_InitializeFromConfig(&config);
    PyConfig_Clear(&config);

    if (PyStatus_Exception(status))
        Py_ExitStatusException(status);

    return InsertDirectory(python.directory);
}

// The browser process runs in python.exe, here its main script runs again like C++ runs the same executable.
static int
RunMainScript(const Python& python)
{
    if (!StartPython(python, true))
        return 1;

    return Py_RunMain();
}

// Like python -m, sys.argv[0] is the module's file.
static ScopedPyObject
ImportMain(const std::wstring& name)
{
    ScopedPyObject unicode(PyUnicode_FromWideChar(name.c_str(), -1));

    if (!unicode)
        return nullptr;

    ScopedPyObject module(PyImport_Import(unicode.get()));

    if (!module)
        return nullptr;

    PyObject* file = PyObject_GetAttrString(module.get(), "__file__");

    if (!file || PyList_SetItem(PySys_GetObject("argv"), 0, file) != 0)
        return nullptr;

    return module;
}

// A capsule of CEF's sandbox info, None without the sandbox.
static ScopedPyObject
CreateSandboxInfo(void* sandbox_info)
{
    if (!sandbox_info)
        return ScopedPyObject(Py_BuildValue(""));

    return ScopedPyObject(PyCapsule_New(sandbox_info, nullptr, nullptr));
}

// Takes |value|'s reference.
static bool
SetAttribute(PyObject* object, const char* name, PyObject* value)
{
    ScopedPyObject owned(value);
    return owned && PyObject_SetAttrString(object, name, owned.get()) == 0;
}

static ScopedPyObject
CreateVersionInfo(const cef_version_info_t* version_info)
{
    ScopedPyObject cef(PyImport_ImportModule("cef"));

    Py_ssize_t position = 0;
    PyObject*  name     = nullptr;
    PyObject*  value    = nullptr;

    while (info && values && PyDict_Next(values, &position, &name, &value))
    {
        if (PyObject_SetAttr(info, name, value) < 0)
            Py_CLEAR(info);
    }

    if (!values)
        Py_CLEAR(info);

    Py_XDECREF(values);
    Py_XDECREF(cef);
    return info;
}

// The browser process runs here too, like bootstrap.exe calls a C++ app's DLL the module's RunWinMain runs.
static int
RunModuleWinMain(const Python& python, HINSTANCE hInstance, LPWSTR lpCmdLine, int nCmdShow, void* sandbox_info,
                 cef_version_info_t* version_info)
{
    if (!StartPython(python, false))
        return 1;

    PyObject* name    = PyUnicode_FromWideChar(python.main.c_str(), -1);
    PyObject* module  = name ? PyImport_Import(name) : nullptr;
    PyObject* sandbox = sandbox_info ? PyCapsule_New(sandbox_info, nullptr, nullptr) : Py_BuildValue("");
    PyObject* info    = module && sandbox && SetMainFile(module) ? CreateVersionInfo(version_info) : nullptr;
    PyObject* result  = info ? PyObject_CallMethod(module, "RunWinMain", "NuiOO", PyLong_FromVoidPtr(hInstance),
                                                   lpCmdLine, nCmdShow, sandbox, info)
                             : nullptr;

    int exit_code = result ? PyLong_AsLong(result) : 1;

    // SystemExit exits here.
    if (PyErr_Occurred())
    {
        exit_code = 1;
        PyErr_Print();
    }

    Py_XDECREF(result);
    Py_XDECREF(info);
    Py_XDECREF(sandbox);
    Py_XDECREF(module);
    Py_XDECREF(name);

    if (Py_FinalizeEx() < 0)
        return 120;

    return exit_code;
}

// Entry point called by bootstrap.exe, CEF's executable for this DLL.
int
RunWinMain(HINSTANCE hInstance, LPTSTR lpCmdLine, int nCmdShow, void* sandbox_info, cef_version_info_t* version_info)
{
    if (GetEnvironment(L"CEFFECT_BOOTSTRAP").empty() && GetEnvironment(L"CEFFECT_SUBPROCESS").empty())
        LoadSharedEnvironment();

    Python module = GetPython(GetEnvironment(L"CEFFECT_BOOTSTRAP"));

    if (!module.main.empty())
        return RunModuleWinMain(module, hInstance, lpCmdLine, nCmdShow, sandbox_info, version_info);

    Python script = GetPython(GetEnvironment(L"CEFFECT_SUBPROCESS"));

    if (!script.main.empty())
        return RunMainScript(script);

    cef_main_args_t main_args{hInstance};
    return RunCefSubprocess(&main_args, sandbox_info);
}
