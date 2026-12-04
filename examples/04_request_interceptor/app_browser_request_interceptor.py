# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef

from .client_request_interceptor import Client
from .window_delegate_request_interceptor import WindowDelegate


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        url = cef.CefCommandLine.GetGlobalCommandLine().GetSwitchValue('url') or 'https://edition.cnn.com'
        browser_view = cef.CefBrowserView.CreateBrowserView(Client(), url, cef.CefBrowserSettings(), None, None, None)
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
