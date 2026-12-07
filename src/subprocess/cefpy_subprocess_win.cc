// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy_subprocess.h"

#include <windows.h>
#include <bcrypt.h>
#include <shellapi.h>
#include <winternl.h>

#include <Python.h>

#include <memory>
#include <string>
#include <vector>

#include "include/cef_sandbox_win.h"
#include "cefpy_environment_win.h"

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
    std::wstring_view libcef_flag = L"--libcef-path=";
    std::wstring      libcef_path;

    for (const std::wstring& argument : GetArguments())
    {
        if (!argument.starts_with(libcef_flag))
            continue;

        libcef_path = argument.substr(libcef_flag.size());
    }

    if (libcef_path.empty())
        return LoadLibraryW(L"libcef.dll");

    return LoadLibraryExW(
        libcef_path.c_str(),
        nullptr,
        LOAD_WITH_ALTERED_SEARCH_PATH);
}

void*
GetLibcefFunction(void* libcef, const char* name)
{
    return reinterpret_cast<void*>(GetProcAddress(static_cast<HMODULE>(libcef), name));
}

// This process's arguments with "main" first, like python.exe gets them.
static std::vector<std::wstring>
GetPythonArguments(const Python& browser_python)
{
    std::vector<std::wstring> python_arguments = GetArguments();

    python_arguments[0] = browser_python.main;

#if PY_VERSION_HEX < 0x030B0000
    // 3.10 has no safe_path, its Py_RunMain puts the directory of argv[0] in
    // sys.path[0].
    if (browser_python.main.starts_with(L"-m "))
        python_arguments[0] = browser_python.directory + L"\\" + browser_python.main;
#endif

    return python_arguments;
}

// The browser process's sys.path[0], Python would find it from the
// executable's directory otherwise.
static bool
InsertDirectory(const std::wstring& directory)
{
    ScopedPyObject directory_object(PyUnicode_FromWideChar(directory.c_str(), -1));

    if (!directory_object)
        return false;

    return PyList_Insert(PySys_GetObject("path"), 0, directory_object.get()) == 0;
}

// Loaded by its full path so the delay load finds it. Py_RunMain runs "main"
// when |run_main| is set.
static bool
StartPython(const Python& browser_python, bool run_main)
{
    if (!LoadLibraryExW(
            browser_python.dll.c_str(),
            nullptr,
            LOAD_WITH_ALTERED_SEARCH_PATH))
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

    std::vector<std::wstring> python_arguments = GetPythonArguments(browser_python);
    std::vector<wchar_t*>     argv;

    for (std::wstring& argument : python_arguments)
        argv.push_back(argument.data());

    PyConfig_SetArgv(&config, static_cast<Py_ssize_t>(argv.size()), argv.data());
    PyConfig_SetString(
        &config,
        &config.executable,
        browser_python.executable.c_str());

    if (run_main && browser_python.main.starts_with(L"-m "))
        PyConfig_SetString(
            &config,
            &config.run_module,
            browser_python.main.substr(3).c_str());
    else if (run_main)
        PyConfig_SetString(
            &config,
            &config.run_filename,
            browser_python.main.c_str());

    PyStatus init_status = Py_InitializeFromConfig(&config);

    PyConfig_Clear(&config);

    if (PyStatus_Exception(init_status))
        Py_ExitStatusException(init_status);

    return InsertDirectory(browser_python.directory);
}

// Like python -m, sys.argv[0] is the module's file.
static ScopedPyObject
ImportMain(const std::wstring& module_name)
{
    ScopedPyObject name_object(PyUnicode_FromWideChar(module_name.c_str(), -1));

    if (!name_object)
        return nullptr;

    ScopedPyObject main_module(PyImport_Import(name_object.get()));

    if (!main_module)
        return nullptr;

    PyObject* module_file = PyObject_GetAttrString(main_module.get(), "__file__");

    if (!module_file)
        return nullptr;

    if (PyList_SetItem(PySys_GetObject("argv"), 0, module_file) != 0)
        return nullptr;

    return main_module;
}

// Takes |attribute_value|'s reference.
static bool
SetAttribute(PyObject* target, const char* name, PyObject* attribute_value)
{
    ScopedPyObject owned_value(attribute_value);

    if (!owned_value)
        return false;

    return PyObject_SetAttrString(target, name, owned_value.get()) == 0;
}

static ScopedPyObject
CreateVersionInfo(const cef_version_info_t* version_info)
{
    ScopedPyObject cef_module(PyImport_ImportModule("cef"));

    if (!cef_module)
        return nullptr;

    ScopedPyObject version_object(PyObject_CallMethod(
        cef_module.get(),
        "cef_version_info_t",
        nullptr));

    if (!version_object)
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "size",
            PyLong_FromSize_t(version_info->size)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "cef_version_major",
            PyLong_FromLong(version_info->cef_version_major)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "cef_version_minor",
            PyLong_FromLong(version_info->cef_version_minor)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "cef_version_patch",
            PyLong_FromLong(version_info->cef_version_patch)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "cef_commit_number",
            PyLong_FromLong(version_info->cef_commit_number)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "chrome_version_major",
            PyLong_FromLong(version_info->chrome_version_major)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "chrome_version_minor",
            PyLong_FromLong(version_info->chrome_version_minor)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "chrome_version_build",
            PyLong_FromLong(version_info->chrome_version_build)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "chrome_version_patch",
            PyLong_FromLong(version_info->chrome_version_patch)))
        return nullptr;

    if (!SetAttribute(
            version_object.get(),
            "sandbox_compat_hash",
            PyUnicode_FromString(version_info->sandbox_compat_hash)))
        return nullptr;

    return version_object;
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
    const Python&       browser_python,
    HINSTANCE           hInstance,
    LPWSTR              lpCmdLine,
    int                 nCmdShow,
    void*               sandbox_info,
    cef_version_info_t* version_info)
{
    ScopedPyObject main_module = ImportMain(browser_python.main);

    if (!main_module)
        return PrintException();

    // A capsule of CEF's sandbox info, None without the sandbox. Not Py_None,
    // data can't be delay loaded.
    ScopedPyObject sandbox_object(
        sandbox_info
            ? PyCapsule_New(sandbox_info, nullptr, nullptr)
            : Py_BuildValue(""));

    if (!sandbox_object)
        return PrintException();

    ScopedPyObject version_object = CreateVersionInfo(version_info);

    if (!version_object)
        return PrintException();

    ScopedPyObject returned_object(PyObject_CallMethod(
        main_module.get(),
        "RunWinMain",
        "NuiOO",
        PyLong_FromVoidPtr(hInstance),
        lpCmdLine,
        nCmdShow,
        sandbox_object.get(),
        version_object.get()));

    if (!returned_object)
        return PrintException();

    long exit_code = PyLong_AsLong(returned_object.get());

    if (PyErr_Occurred())
        return PrintException();

    return static_cast<int>(exit_code);
}

// The browser process runs here too, like bootstrap.exe calls a C++ app's DLL
// the module's RunWinMain runs.
static int
RunModuleWinMain(
    const Python&       browser_python,
    HINSTANCE           hInstance,
    LPWSTR              lpCmdLine,
    int                 nCmdShow,
    void*               sandbox_info,
    cef_version_info_t* version_info)
{
    if (!StartPython(browser_python, false))
        return 1;

    int exit_code = CallRunWinMain(
        browser_python,
        hInstance,
        lpCmdLine,
        nCmdShow,
        sandbox_info,
        version_info);

    if (Py_FinalizeEx() < 0)
        return 120;

    return exit_code;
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
    if (GetEnvironment(kBootstrapVariable).empty() &&
        GetEnvironment(kSubprocessVariable).empty())
        LoadSharedEnvironment();

    Python bootstrap_python = GetPython(kBootstrapVariable);

    if (!bootstrap_python.main.empty())
        return RunModuleWinMain(
            bootstrap_python,
            hInstance,
            lpCmdLine,
            nCmdShow,
            sandbox_info,
            version_info);

    Python subprocess_python = GetPython(kSubprocessVariable);

    if (subprocess_python.main.empty())
    {
        cef_main_args_t main_args{hInstance};

        return RunCefSubprocess(&main_args, sandbox_info);
    }

    // The browser process runs in python.exe, its main script runs again here,
    // like C++ runs the same executable.
    if (!StartPython(subprocess_python, true))
        return 1;

    return Py_RunMain();
}
