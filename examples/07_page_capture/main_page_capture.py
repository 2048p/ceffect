# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys
import urllib.parse
from typing import TYPE_CHECKING

import cef
from examples.shared import app_factory
from examples.shared.main_util import CreateCommandLine, GetProcessType, ProcessType

from .app_browser_page_capture import BrowserApp
from .client_page_capture import Client

if TYPE_CHECKING:
    from types import CapsuleType


# Everything after the platform's entry point, |main_args| has the command line.
def RunMain(main_args: cef.CefMainArgs, sandbox_info: 'CapsuleType | None') -> int:
    # Create a temporary CommandLine object. CEF's global one only exists once
    # it's initialized.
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

    arguments = [argument for argument in sys.argv[1:] if not argument.startswith('-')]
    url = arguments[0] if arguments else 'https://www.python.org'
    output = command_line.GetSwitchValue('out') or urllib.parse.urlsplit(url).hostname or 'page'
    client = Client(
        url,
        output,
        int(command_line.GetSwitchValue('width') or 1280),
        int(command_line.GetSwitchValue('height') or 800),
        command_line.HasSwitch('mobile'),
    )

    # This is the browser process, its CefApp captures the page with the client.
    assert isinstance(app, BrowserApp)
    app.client = client

    settings = cef.CefSettings()

    if not cef.CefInitialize(main_args, settings, app, sandbox_info):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return client.exit_code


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
