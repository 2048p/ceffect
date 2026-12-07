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

// A reference to a Python object, released when it goes out of scope.
using ScopedPyObject = std::unique_ptr<
    PyObject,
    decltype([](PyObject* python_object) { Py_DECREF(python_object); })>;

// The process that launched this one, the browser process.
static DWORD
GetParentProcessId()
{
    PROCESS_BASIC_INFORMATION information{};

    NtQueryInformationProcess(
        GetCurrentProcess(),
        ProcessBasicInformation,
        &information,
        sizeof(information),
        nullptr);

    return static_cast<DWORD>(reinterpret_cast<ULONG_PTR>(information.Reserved3));
}

static std::wstring
ReadSharedEnvironment(DWORD browser_process_id)
{
    HANDLE environment_file = CreateFileW(
        GetSharedEnvironmentPath(browser_process_id).c_str(),
        GENERIC_READ,
        FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
        nullptr,
        OPEN_EXISTING,
        0,
        nullptr);

    if (environment_file == INVALID_HANDLE_VALUE)
        return {};

    std::wstring environment(65536, L'\0');
    DWORD        read_bytes = 0;

    ReadFile(
        environment_file,
        environment.data(),
        static_cast<DWORD>(environment.size() * sizeof(wchar_t)),
        &read_bytes,
        nullptr);

    CloseHandle(environment_file);
    environment.resize(read_bytes / sizeof(wchar_t));

    return environment;
}

// Sandboxed processes get them from the browser process, it launches them.
// Each is name=value, ending in \0.
static void
LoadSharedEnvironment()
{
    for (const std::wstring& name_value :
         Split(ReadSharedEnvironment(GetParentProcessId()), L'\0'))
    {
        size_t separator_index = name_value.find(L'=');

        if (separator_index == std::wstring::npos)
            continue;

        SetEnvironmentVariableW(
            name_value.substr(0, separator_index).c_str(),
            name_value.c_str() + separator_index + 1);
    }
}

// The executable's, this DLL has no __wargv of its own.
static std::vector<std::wstring>
GetArguments()
{
    int     argc = 0;
    LPWSTR* argv = CommandLineToArgvW(GetCommandLineW(), &argc);

    std::vector<std::wstring> command_line_arguments(argv, argv + argc);

    LocalFree(argv);

    return command_line_arguments;
}

void*
LoadLibcef()
{
    std::wstring_view argument = L"--libcef-path=";
    std::wstring      path;

    for (const std::wstring& value : GetArguments())
        if (value.starts_with(argument))
            path = value.substr(argument.size());

    if (path.empty())
        return LoadLibraryW(L"libcef.dll");

    return LoadLibraryExW(path.c_str(), nullptr, LOAD_WITH_ALTERED_SEARCH_PATH);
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
    // 3.10 has no safe_path, its Py_RunMain puts the directory of argv[0] in
    // sys.path[0].
    if (python.main.starts_with(L"-m "))
        arguments[0] = python.directory + L"\\" + python.main;
#endif

    return arguments;
}

// The browser process's sys.path[0], Python would find it from the
// executable's directory otherwise.
static bool
InsertDirectory(const std::wstring& directory)
{
    ScopedPyObject path(PyUnicode_FromWideChar(directory.c_str(), -1));
    return path && PyList_Insert(PySys_GetObject("path"), 0, path.get()) == 0;
}

// Loaded by its full path so the delay load finds it. Py_RunMain runs "main"
// when |run_main| is set.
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
    // 3.10 seeds its hashes with CryptGenRandom, which fails in the sandboxed
    // processes and Python can't start.
    config.use_hash_seed = 1;

    BCryptGenRandom(
        nullptr,
        reinterpret_cast<PUCHAR>(&config.hash_seed),
        sizeof(config.hash_seed),
        BCRYPT_USE_SYSTEM_PREFERRED_RNG);
#endif

    std::vector<std::wstring> arguments = GetPythonArguments(python);
    std::vector<wchar_t*>     argv;

    for (std::wstring& argument : arguments)
        argv.push_back(argument.data());

    PyConfig_SetArgv(&config, static_cast<Py_ssize_t>(argv.size()), argv.data());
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

// Takes |value|'s reference.
static bool
SetAttribute(PyObject* object, const char* name, PyObject* value)
{
    ScopedPyObject owned(value);
    return owned && PyObject_SetAttrString(object, name, owned.get()) == 0;
}

static ScopedPyObject
CreateVersionInfo(const cef_version_info_t* info)
{
    ScopedPyObject cef(PyImport_ImportModule("cef"));

    if (!cef)
        return nullptr;

    ScopedPyObject result(PyObject_CallMethod(cef.get(), "cef_version_info_t", nullptr));
    PyObject*      self = result.get();

    if (!self ||
        !SetAttribute(self, "size",                 PyLong_FromSize_t(info->size)) ||
        !SetAttribute(self, "cef_version_major",    PyLong_FromLong(info->cef_version_major)) ||
        !SetAttribute(self, "cef_version_minor",    PyLong_FromLong(info->cef_version_minor)) ||
        !SetAttribute(self, "cef_version_patch",    PyLong_FromLong(info->cef_version_patch)) ||
        !SetAttribute(self, "cef_commit_number",    PyLong_FromLong(info->cef_commit_number)) ||
        !SetAttribute(self, "chrome_version_major", PyLong_FromLong(info->chrome_version_major)) ||
        !SetAttribute(self, "chrome_version_minor", PyLong_FromLong(info->chrome_version_minor)) ||
        !SetAttribute(self, "chrome_version_build", PyLong_FromLong(info->chrome_version_build)) ||
        !SetAttribute(self, "chrome_version_patch", PyLong_FromLong(info->chrome_version_patch)) ||
        !SetAttribute(self, "sandbox_compat_hash",  PyUnicode_FromString(info->sandbox_compat_hash)))
        return nullptr;

    return result;
}

// SystemExit exits here.
static int
PrintException()
{
    PyErr_Print();
    return 1;
}

// The module's RunWinMain, called like bootstrap.exe calls a C++ app's.
static int
CallRunWinMain(
    const Python&       python,
    HINSTANCE           hInstance,
    LPWSTR              lpCmdLine,
    int                 nCmdShow,
    void*               sandbox_info,
    cef_version_info_t* version_info)
{
    ScopedPyObject module = ImportMain(python.main);

    if (!module)
        return PrintException();

    // A capsule of CEF's sandbox info, None without the sandbox. Not Py_None,
    // data can't be delay loaded.
    ScopedPyObject sandbox(
        sandbox_info ? PyCapsule_New(sandbox_info, nullptr, nullptr) : Py_BuildValue(""));

    if (!sandbox)
        return PrintException();

    ScopedPyObject info = CreateVersionInfo(version_info);

    if (!info)
        return PrintException();

    ScopedPyObject result(PyObject_CallMethod(
        module.get(),
        "RunWinMain",
        "NuiOO",
        PyLong_FromVoidPtr(hInstance),
        lpCmdLine,
        nCmdShow,
        sandbox.get(),
        info.get()));

    long exit_code = result ? PyLong_AsLong(result.get()) : 1;

    if (PyErr_Occurred())
        return PrintException();

    return static_cast<int>(exit_code);
}

// The browser process runs here too, like bootstrap.exe calls a C++ app's DLL
// the module's RunWinMain runs.
static int
RunModuleWinMain(
    const Python&       python,
    HINSTANCE           hInstance,
    LPWSTR              lpCmdLine,
    int                 nCmdShow,
    void*               sandbox_info,
    cef_version_info_t* version_info)
{
    if (!StartPython(python, false))
        return 1;

    int exit_code = CallRunWinMain(
        python,
        hInstance,
        lpCmdLine,
        nCmdShow,
        sandbox_info,
        version_info);

    return Py_FinalizeEx() < 0 ? 120 : exit_code;
}

// Entry point called by bootstrap.exe, CEF's executable for this DLL.
int
RunWinMain(
    HINSTANCE           hInstance,
    LPTSTR              lpCmdLine,
    int                 nCmdShow,
    void*               sandbox_info,
    cef_version_info_t* version_info)
{
    if (GetEnvironment(kBootstrapVariable).empty() && GetEnvironment(kSubprocessVariable).empty())
        LoadSharedEnvironment();

    Python module = GetPython(kBootstrapVariable);

    if (!module.main.empty())
        return RunModuleWinMain(
            module,
            hInstance,
            lpCmdLine,
            nCmdShow,
            sandbox_info,
            version_info);

    Python script = GetPython(kSubprocessVariable);

    // The browser process runs in python.exe, its main script runs again here,
    // like C++ runs the same executable.
    if (!script.main.empty())
        return StartPython(script, true) ? Py_RunMain() : 1;

    cef_main_args_t main_args{hInstance};
    return RunCefSubprocess(&main_args, sandbox_info);
}
