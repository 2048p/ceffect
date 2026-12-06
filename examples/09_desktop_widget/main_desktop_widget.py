# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys
from typing import TYPE_CHECKING

import cef
from examples.shared import app_factory
from examples.shared.main_util import CreateCommandLine, GetProcessType, ProcessType

if TYPE_CHECKING:
    from types import CapsuleType


def RunMain(main_args: cef.CefMainArgs, sandbox_info: 'CapsuleType | None') -> int:
    # Create a temporary CommandLine object.
    command_line = CreateCommandLine(main_args)

    # Create a CefApp of the correct process type.
    match GetProcessType(command_line):
        case ProcessType.PROCESS_TYPE_BROWSER:
            app = app_factory.CreateBrowserProcessApp()
        case ProcessType.PROCESS_TYPE_RENDERER:
            app = app_factory.CreateRendererProcessApp()
        case ProcessType.PROCESS_TYPE_OTHER:
            app = app_factory.CreateOtherProcessApp()

    exit_code = cef.CefExecuteProcess(main_args, app, sandbox_info)
    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()

    settings.windowless_rendering_enabled = True

    if not cef.CefInitialize(main_args, settings, app, sandbox_info):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return 0


if sys.platform == 'win32':
    # Entry point called by bootstrap.exe when built as a DLL.
    def RunWinMain(
        hInstance: int,
        lpCmdLine: str,
        nCmdShow: int,
        sandbox_info: 'CapsuleType | None',
        version_info: cef.cef_version_info_t,
    ) -> int:
        # Provide CEF with command-line arguments.
        return RunMain(cef.CefMainArgs(hInstance), sandbox_info)

else:
    # Entry point function for all processes.
    def main(argc: int, argv: list[str]) -> int:
        # Provide CEF with command-line arguments.
        return RunMain(cef.CefMainArgs(argc, argv), None)
