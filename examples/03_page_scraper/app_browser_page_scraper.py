# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

import cef

from .client_page_scraper import Client
from .window_delegate_page_scraper import WindowDelegate


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

        self.urls = [argument for argument in sys.argv[1:] if not argument.startswith('-')] or [
            # Pages scraped when none are given.
            'https://www.python.org',
            'https://github.com/chromiumembedded/cef',
        ]

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        cef.CefWindow.CreateTopLevelWindow(
            WindowDelegate(
                cef.CefBrowserView.CreateBrowserView(
                    Client(self.urls), self.urls[0], cef.CefBrowserSettings(), None, None, None
                )
            )
        )


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
