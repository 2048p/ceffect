# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef

from .client_page_capture import Client
from .window_delegate_page_capture import WindowDelegate


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

        # Given by wWinMain(), it parses the command line before CEF is initialized.
        self.client: Client | None = None

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        assert self.client
        cef.CefWindow.CreateTopLevelWindow(
            WindowDelegate(
                cef.CefBrowserView.CreateBrowserView(
                    self.client, 'about:blank', cef.CefBrowserSettings(), None, None, None
                )
            )
        )


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
