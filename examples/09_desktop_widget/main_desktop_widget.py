# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

import cef
from examples.shared import app_factory
from examples.shared.main_util import CreateCommandLine, GetProcessType, ProcessType


def RunMain(main_args: cef.CefMainArgs) -> int:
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

    exit_code = cef.CefExecuteProcess(main_args, app, None)
    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()
    settings.no_sandbox = True
    settings.windowless_rendering_enabled = True

    if not cef.CefInitialize(main_args, settings, app, None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return 0


# Entry point function for all processes.
if sys.platform == 'win32':

    def wWinMain(hInstance: int) -> int:
        # Provide CEF with command-line arguments.
        return RunMain(cef.CefMainArgs(hInstance))

else:

    def main(argc: int, argv: list[str]) -> int:
        # Provide CEF with command-line arguments.
        return RunMain(cef.CefMainArgs(argc, argv))
