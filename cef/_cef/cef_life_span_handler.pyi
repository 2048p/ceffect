# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser

class CefLifeSpanHandler:
    """
    Implement this interface to handle events related to browser life span. The
    methods of this class will be called on the UI thread unless otherwise
    indicated.
    """

