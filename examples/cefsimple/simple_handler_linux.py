# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TYPE_CHECKING

import cef

if TYPE_CHECKING:
    from .simple_handler import SimpleHandler

PropModeReplace = 0

libX11 = ctypes.CDLL('libX11.so.6')
libX11.XInternAtoms.argtypes = [
    ctypes.c_void_p,
    ctypes.POINTER(ctypes.c_char_p),
    ctypes.c_int,
    ctypes.c_int,
    ctypes.POINTER(ctypes.c_ulong),
]
libX11.XChangeProperty.argtypes = [
    ctypes.c_void_p,
    ctypes.c_ulong,
    ctypes.c_ulong,
    ctypes.c_ulong,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_char_p,
    ctypes.c_int,
]
libX11.XStoreName.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_char_p]


def PlatformTitleChange(self: 'SimpleHandler', browser: cef.CefBrowser, title: str) -> None:
    titleStr = title.encode()

    # Retrieve the X11 display shared with Chromium.
    display = cef.cef_get_xdisplay()

    assert display

    # Retrieve the X11 window handle for the browser.
    window = browser.GetHost().GetWindowHandle()

    if not window:
        return

    # Retrieve the atoms required by the below XChangeProperty call.
    atoms = (ctypes.c_ulong * 2)()
    atoms_interned = libX11.XInternAtoms(
        display, (ctypes.c_char_p * 2)(b'_NET_WM_NAME', b'UTF8_STRING'), 2, False, atoms
    )

    assert atoms_interned

    # Set the window title.
    libX11.XChangeProperty(
        display, window, atoms[0], atoms[1], 8, PropModeReplace, titleStr, len(titleStr)
    )

    # TODO(erg): This is technically wrong. So XStoreName and friends expect
    # this in Host Portable Character Encoding instead of UTF-8, which I believe
    # is Compound Text. This shouldn't matter 90% of the time since this is the
    # fallback to the UTF8 property above.
    libX11.XStoreName(display, browser.GetHost().GetWindowHandle(), titleStr)
