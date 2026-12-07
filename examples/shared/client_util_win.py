# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef

user32 = ctypes.WinDLL('user32')
user32.SetWindowTextW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p]


def PlatformTitleChange(browser: cef.CefBrowser, title: str) -> None:
    user32.SetWindowTextW(browser.GetHost().GetWindowHandle(), title)
