# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef

libX11 = ctypes.CDLL('libX11.so.6')
libX11.XResizeWindow.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_uint, ctypes.c_uint]
libX11.XFlush.argtypes = [ctypes.c_void_p]


# The browser's window belongs to CEF's UI thread and the X display it shares,
# the resize is posted there. Chromium never flushes that display itself.
def PlatformResize(browser: cef.CefBrowser, width: int, height: int) -> None:
    def Resize() -> None:
        window = browser.GetHost().GetWindowHandle()

        if not window:
            return

        display = cef.cef_get_xdisplay()

        libX11.XResizeWindow(display, window, width, height)
        libX11.XFlush(display)

    cef.CefPostTask(cef.TID_UI, Resize)
