# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TYPE_CHECKING

import cef

from .simple_app import SimpleApp

if TYPE_CHECKING:
    from types import CapsuleType

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetCommandLineW.restype = ctypes.c_wchar_p


def RunMain(
    hInstance: int, lpCmdLine: str, nCmdShow: int, sandbox_info: 'CapsuleType | None'
) -> int:
    # Provide CEF with command-line arguments.
    main_args = cef.CefMainArgs(hInstance)

    # CEF applications have multiple sub-processes (render, GPU, etc) that share
    # the same executable. This function checks the command-line and, if this is
    # a sub-process, executes the appropriate logic.
    exit_code = cef.CefExecuteProcess(main_args, None, sandbox_info)

    if exit_code >= 0:
        # The sub-process has completed so return here.
        return exit_code

    # Parse command-line arguments for use in this method.
    cef.CefCommandLine.CreateCommandLine().InitFromString(kernel32.GetCommandLineW())

    # Specify CEF global settings here.
    settings = cef.CefSettings()

    if not sandbox_info:
        settings.no_sandbox = True

    # Initialize the CEF browser process. May return false if initialization
    # fails or if early exit is desired (for example, due to process singleton
    # relaunch behavior).
    if not cef.CefInitialize(main_args, settings, SimpleApp(), sandbox_info):
        return cef.CefGetExitCode()

    # Run the CEF message loop. This will block until CefQuitMessageLoop() is
    # called.
    cef.CefRunMessageLoop()

    # Shut down CEF.
    cef.CefShutdown()

    return 0


# Entry point called by bootstrap.exe when built as a DLL.
def RunWinMain(
    hInstance: int,
    lpCmdLine: str,
    nCmdShow: int,
    sandbox_info: 'CapsuleType | None',
    version_info: cef.cef_version_info_t,
) -> int:
    return RunMain(hInstance, lpCmdLine, nCmdShow, sandbox_info)
