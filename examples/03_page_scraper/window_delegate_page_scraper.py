# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    # The window is created hidden and stays that way.
    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def GetPreferredSize(self, view: cef.CefView) -> cef.CefSize:
        # Pages lay themselves out for this size.
        return cef.CefSize(1280, 800)

    def GetInitialShowState(self, window: cef.CefWindow) -> cef.cef_show_state_t:
        return cef.CEF_SHOW_STATE_HIDDEN
