# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A desktop window whose whole UI is HTML kept in a Python string. The smallest app
# you can build on CEF: one client, one Views window, one data: URI.

import ctypes
import sys

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Hello from Python</title>
<style>
  body { margin: 0; height: 100vh; display: grid; place-items: center; font: 16px system-ui;
         background: linear-gradient(135deg, #1e3c72, #2a5298); color: white; }
  main { text-align: center; }
  h1 { font-weight: 300; font-size: 42px; margin: 0 0 12px; }
  button { font: inherit; padding: 8px 20px; border: 0; border-radius: 6px; cursor: pointer; }
</style>
</head>
<body>
<main>
  <h1>Hello from Python</h1>
  <p>This page is a string in the script that opened this window.</p>
  <button onclick="this.textContent = 'Clicked ' + (++this.dataset.count || (this.dataset.count = 1)) + ' times'">
    Click me
  </button>
</main>
</body>
</html>
"""


def GetDataURI(data: str, mime_type: str) -> str:
    # Returns a data: URI with the specified contents.
    encoded = data.encode()
    return 'data:' + mime_type + ';base64,' + cef.CefURIEncode(cef.CefBase64Encode(encoded, len(encoded)), False)


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    # The page's <title> becomes the window's.
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        if browser_view := cef.CefBrowserView.GetForBrowser(browser):
            if window := browser_view.GetWindow():
                window.SetTitle(title)

    # Only one browser, closing it ends the app.
    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        cef.CefQuitMessageLoop()


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)
        window.CenterWindow(cef.CefSize(640, 400))
        window.Show()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def CanClose(self, window: cef.CefWindow) -> bool:
        # The browser gets to run its unload handlers before the window goes away.
        browser = self.browser_view.GetBrowser() if self.browser_view else None
        return browser.GetHost().TryCloseBrowser() if browser else True

    def GetMinimumSize(self, view: cef.CefView) -> cef.CefSize:
        return cef.CefSize(400, 300)


class App(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        browser_view = cef.CefBrowserView.CreateBrowserView(
            Client(), GetDataURI(HTML, 'text/html'), cef.CefBrowserSettings(), None, None, None
        )
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))


def main() -> int:
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))

    # Subprocesses (renderer, GPU...) run this same script and stop here.
    exit_code = cef.CefExecuteProcess(main_args, None, None)
    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()
    settings.no_sandbox = True

    if not cef.CefInitialize(main_args, settings, App(), None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
