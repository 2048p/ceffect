# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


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
        if not self.browser_view:
            return True

        browser = self.browser_view.GetBrowser()

        if not browser:
            return True

        return browser.GetHost().TryCloseBrowser()

    def GetMinimumSize(self, view: cef.CefView) -> cef.CefSize:
        return cef.CefSize(400, 300)
