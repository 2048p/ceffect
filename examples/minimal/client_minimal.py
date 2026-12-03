# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import client_util


# Minimal implementation of client handlers.
class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        # Call the default shared implementation.
        client_util.OnTitleChange(browser, title)

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        client_util.OnAfterCreated(browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # Call the default shared implementation.
        return client_util.DoClose(browser)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        client_util.OnBeforeClose(browser)
