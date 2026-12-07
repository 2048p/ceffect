# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import browser_util, resource_util

from .client_impl import Client


def GetStartupURL() -> str:
    return resource_util.kTestOrigin + 'message_router.html'


# Implementation of CefApp for the browser process.
class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    # CefApp methods:
    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnBeforeCommandLineProcessing(
        self, process_type: str, command_line: cef.CefCommandLine
    ) -> None:
        # Command-line flags can be modified in this callback.
        # |process_type| is empty for the browser process. Nothing to modify on
        # Windows, only macOS disables its keychain prompt here.
        pass

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        # Create the browser window.
        startup_url = GetStartupURL()

        browser_util.CreateBrowser(Client(startup_url), startup_url, cef.CefBrowserSettings())


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
