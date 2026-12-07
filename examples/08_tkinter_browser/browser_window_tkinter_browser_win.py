# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef

user32 = ctypes.WinDLL('user32')
user32.SetWindowPos.argtypes = [
    ctypes.c_void_p,
    ctypes.c_void_p,
    *[ctypes.c_int] * 4,
    ctypes.c_uint,
]

SWP_NOZORDER = 0x4
SWP_NOACTIVATE = 0x10
SWP_ASYNCWINDOWPOS = 0x4000


# The browser's window belongs to CEF's UI thread, it gets the move as a
# message instead of this thread waiting for it.
def PlatformResize(browser: cef.CefBrowser, width: int, height: int) -> None:
    hwnd = browser.GetHost().GetWindowHandle()

    if not hwnd:
        return

    user32.SetWindowPos(
        hwnd, None, 0, 0, width, height, SWP_NOZORDER | SWP_NOACTIVATE | SWP_ASYNCWINDOWPOS
    )
