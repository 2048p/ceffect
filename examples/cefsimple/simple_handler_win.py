# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TYPE_CHECKING

import cef

if TYPE_CHECKING:
    from .simple_handler import SimpleHandler


def PlatformTitleChange(self: 'SimpleHandler', browser: cef.CefBrowser, title: str) -> None:
    hwnd = browser.GetHost().GetWindowHandle()

    if not hwnd:
        return

    ctypes.windll.user32.SetWindowTextW(ctypes.c_void_p(hwnd), title)
