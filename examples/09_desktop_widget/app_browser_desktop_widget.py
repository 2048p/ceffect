# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

import cef
from examples.shared import resource_util

if sys.platform == 'win32':
    from .client_desktop_widget_win import Widget
else:
    from .client_desktop_widget_linux import Widget


class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        widget = Widget()

        window_info = cef.CefWindowInfo()
        if sys.platform == 'win32':
            window_info.SetAsWindowless(widget.hwnd)
        else:
            window_info.SetAsWindowless(widget.window)

        # Transparent where the page is, the desktop shows through.
        settings = cef.CefBrowserSettings()
        settings.windowless_frame_rate = 60
        settings.background_color = 0

        html = resource_util.GetResourceString('desktop_widget.html')
        assert html
        url = 'data:text/html;base64,' + cef.CefURIEncode(cef.CefBase64Encode(html, len(html)), False)
        cef.CefBrowserHost.CreateBrowser(window_info, widget, url, settings, None, None)


def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()
