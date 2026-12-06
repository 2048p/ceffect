# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TYPE_CHECKING

import cef
from examples.shared import app_factory
from examples.shared.client_manager import ClientManager
from examples.shared.main_util import CreateCommandLine, GetProcessType, ProcessType

if TYPE_CHECKING:
    from types import CapsuleType


# Entry point function for all processes.
def wWinMain(hInstance: int, sandbox_info: 'CapsuleType | None') -> int:
    # Provide CEF with command-line arguments.
    main_args = cef.CefMainArgs(hInstance)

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

    # CEF applications have multiple sub-processes (render, plugin, GPU, etc)
    # that share the same executable. This function checks the command-line and,
    # if this is a sub-process, executes the appropriate logic.
    exit_code = cef.CefExecuteProcess(main_args, app, sandbox_info)
    if exit_code >= 0:
        # The sub-process has completed so return here.
        return exit_code

    # Create the singleton manager instance.
    manager = ClientManager()

    # Specify CEF global settings here.
    settings = cef.CefSettings()

    if not sandbox_info:
        settings.no_sandbox = True

    # Initialize the CEF browser process. The first browser instance will be
    # created in CefBrowserProcessHandler::OnContextInitialized() after CEF has
    # been initialized. May return false if initialization fails or if early exit
    # is desired (for example, due to process singleton relaunch behavior).
    if not cef.CefInitialize(main_args, settings, app, sandbox_info):
        return 1

    # Run the CEF message loop. This will block until CefQuitMessageLoop() is
    # called.
    cef.CefRunMessageLoop()

    # Shut down CEF.
    cef.CefShutdown()

    del manager
    return 0
