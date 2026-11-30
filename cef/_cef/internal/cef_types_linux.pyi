# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

def cef_get_xdisplay() -> int:
    """
    Return the singleton X11 display shared with Chromium. The display is not
    thread-safe and must only be accessed on the browser process UI thread.
    """
