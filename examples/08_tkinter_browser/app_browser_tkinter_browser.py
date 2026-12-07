# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef

from .browser_window_tkinter_browser import BrowserWindow
from .client_tkinter_browser import Client


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

        # Given by RunMain(), tkinter is created on the main thread before CEF starts.
        self.ui: BrowserWindow | None = None

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    # On CEF's UI thread, where tkinter can't be used, once it's running.
    def OnContextInitialized(self) -> None:
        assert self.ui

        window_info = cef.CefWindowInfo()

        window_info.SetAsChild(self.ui.view_handle, cef.CefRect(0, 0, *self.ui.view_size))

        # Alloy style is the one meant for embedding, no Chrome UI of its own.
        window_info.runtime_style = cef.CEF_RUNTIME_STYLE_ALLOY

        cef.CefBrowserHost.CreateBrowser(
            window_info,
            Client(self.ui),
            'https://www.python.org',
            cef.CefBrowserSettings(),
            None,
            None,
        )


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
