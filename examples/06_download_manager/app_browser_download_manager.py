# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import json

import cef
from examples.shared import resource_util

from .client_download_manager import Client, GetDownloadDirectory
from .window_delegate_download_manager import WindowDelegate


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        html = resource_util.GetResourceString('download_manager.html')

        assert html

        html = html.replace(b'$FOLDER', json.dumps(str(GetDownloadDirectory())).encode())

        cef.CefWindow.CreateTopLevelWindow(
            WindowDelegate(
                cef.CefBrowserView.CreateBrowserView(
                    Client(),
                    'data:text/html;base64,'
                    + cef.CefURIEncode(cef.CefBase64Encode(html, len(html)), False),
                    cef.CefBrowserSettings(),
                    None,
                    None,
                    None,
                )
            )
        )


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
