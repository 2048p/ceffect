# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import resource_util

from .client_javascript_api import Client
from .window_delegate_javascript_api import WindowDelegate


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        html_bytes = resource_util.GetResourceString('javascript_api.html')

        assert html_bytes
        cef.CefWindow.CreateTopLevelWindow(
            WindowDelegate(
                cef.CefBrowserView.CreateBrowserView(
                    Client(),
                    'data:text/html;base64,'
                    + cef.CefURIEncode(cef.CefBase64Encode(html_bytes, len(html_bytes)), False),
                    cef.CefBrowserSettings(),
                    None,
                    None,
                    None,
                )
            )
        )


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
