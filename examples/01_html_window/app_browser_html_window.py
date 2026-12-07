# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import resource_util

from .client_html_window import Client
from .window_delegate_html_window import WindowDelegate


def GetDataURI(data: str, mime_type: str) -> str:
    # Returns a data: URI with the specified contents.
    data_bytes = data.encode()

    return (
        'data:'
        + mime_type
        + ';base64,'
        + cef.CefURIEncode(cef.CefBase64Encode(data_bytes, len(data_bytes)), False)
    )


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        html = resource_util.GetResourceString('html_window.html')

        assert html
        cef.CefWindow.CreateTopLevelWindow(
            WindowDelegate(
                cef.CefBrowserView.CreateBrowserView(
                    Client(),
                    GetDataURI(html.decode(), 'text/html'),
                    cef.CefBrowserSettings(),
                    None,
                    None,
                    None,
                )
            )
        )


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
