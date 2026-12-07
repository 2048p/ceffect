# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.minimal.client_minimal import Client
from examples.shared import browser_util

from .scheme_handler_impl import RegisterSchemeHandlerFactory
from .scheme_strings import kDomain, kFileName, kScheme, kSchemeRegistrationOptions


def GetStartupURL() -> str:
    return kScheme + '://' + kDomain + '/' + kFileName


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

    def OnRegisterCustomSchemes(self, registrar: cef.CefSchemeRegistrar) -> None:
        # Register the custom scheme as standard and secure.
        # Must be the same implementation in all processes.
        registrar.AddCustomScheme(kScheme, kSchemeRegistrationOptions)

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        # Register the custom scheme handler factory.
        RegisterSchemeHandlerFactory()

        # Create the browser window.
        browser_util.CreateBrowser(Client(), GetStartupURL(), cef.CefBrowserSettings())


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
