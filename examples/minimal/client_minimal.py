# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import client_util


# Minimal implementation of client handlers.
class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        # Call the default shared implementation.
        client_util.OnTitleChange(browser, title)

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        client_util.OnAfterCreated(browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # Call the default shared implementation.
        return client_util.DoClose(browser)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        OnBeforeClose(browser)


# Minimal implementation of CefApp for the browser process.
class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    # CefApp methods:
    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnBeforeCommandLineProcessing(self, process_type: str, command_line: cef.CefCommandLine) -> None:
        # Command-line flags can be modified in this callback.
        # |process_type| is empty for the browser process. Nothing to modify on
        # Windows, only macOS disables its keychain prompt here.
        pass

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        # Create the browser window.
        CreateBrowser(Client(), kStartupURL, cef.CefBrowserSettings())


# Called in the main browser process to create the CefApp for that process.
def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()


# Called in the renderer sub-process to create the CefApp for that process.
def CreateRendererProcessApp() -> cef.CefApp | None:
    return None


# Called in other sub-processes to create the CefApp for that process.
def CreateOtherProcessApp() -> cef.CefApp | None:
    return None


# Entry point function for all processes.
def main() -> int:
    # Provide CEF with command-line arguments.
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))

    # Create a temporary CommandLine object.
    command_line = CreateCommandLine(main_args)

    # Create a CefApp of the correct process type.
    match GetProcessType(command_line):
        case ProcessType.PROCESS_TYPE_BROWSER:
            app = CreateBrowserProcessApp()
        case ProcessType.PROCESS_TYPE_RENDERER:
            app = CreateRendererProcessApp()
        case ProcessType.PROCESS_TYPE_OTHER:
            app = CreateOtherProcessApp()

    # CEF applications have multiple sub-processes (render, plugin, GPU, etc)
    # that share the same executable. This function checks the command-line and,
    # if this is a sub-process, executes the appropriate logic.
    exit_code = cef.CefExecuteProcess(main_args, app, None)
    if exit_code >= 0:
        # The sub-process has completed so return here.
        return exit_code

    # Create the singleton manager instance.
    manager = ClientManager()

    # Specify CEF global settings here.
    settings = cef.CefSettings()
    settings.no_sandbox = True

    # Initialize the CEF browser process. The first browser instance will be
    # created in CefBrowserProcessHandler::OnContextInitialized() after CEF has
    # been initialized. May return false if initialization fails or if early exit
    # is desired (for example, due to process singleton relaunch behavior).
    if not cef.CefInitialize(main_args, settings, app, None):
        return 1

    # Run the CEF message loop. This will block until CefQuitMessageLoop() is
    # called.
    cef.CefRunMessageLoop()

    # Shut down CEF.
    cef.CefShutdown()

    del manager
    return 0


if __name__ == '__main__':
    sys.exit(main())
