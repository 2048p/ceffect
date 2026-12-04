# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    # Pages only render while their window is shown.
    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)
        window.Show()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def GetPreferredSize(self, view: cef.CefView) -> cef.CefSize:
        return cef.CefSize(1024, 768)
