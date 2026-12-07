# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        browser_view = cef.CefBrowserView.GetForBrowser(browser)

        if not browser_view:
            return

        window = browser_view.GetWindow()

        if not window:
            return

        window.SetTitle(title)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        cef.CefQuitMessageLoop()
