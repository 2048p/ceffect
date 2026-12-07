# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

import cef

from .browser_window_tkinter_browser import BrowserWindow


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefLoadHandler):
    def __init__(self, ui: BrowserWindow) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefLoadHandler.__init__(self)

        self.ui = ui

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    # On CEF's UI thread, everything for tkinter goes through ui.Queue.
    def OnAddressChange(self, browser: cef.CefBrowser, frame: cef.CefFrame, url: str) -> None:
        if not frame.IsMain():
            return

        self.ui.Queue(self.ui.SetAddress, url)

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        self.ui.Queue(self.ui.root.title, title)

    def OnStatusMessage(self, browser: cef.CefBrowser, value: str) -> None:
        self.ui.Queue(self.ui.status.set, value)

    def OnLoadingProgressChange(self, browser: cef.CefBrowser, progress: float) -> None:
        self.ui.Queue(self.ui.progress.set, progress * 100)

    def OnLoadingStateChange(
        self, browser: cef.CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool
    ) -> None:
        self.ui.Queue(self.ui.SetNavigation, isLoading, canGoBack, canGoForward)

    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.ui.Queue(self.ui.SetBrowser, browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # The browser is ready to go. On Windows CEF now sends the tkinter window
        # a close notification (WM_CLOSE) and that one is let through, on X11 CEF
        # only destroys its own window and OnBeforeClose() closes tkinter's.
        self.ui.closing = True

        return False

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Nothing else touches the browser, on Windows tkinter is gone by now.
        self.ui.browser = None

        if sys.platform != 'win32':
            self.ui.Queue(self.ui.OnClose)

        self.ui.closed.set()
