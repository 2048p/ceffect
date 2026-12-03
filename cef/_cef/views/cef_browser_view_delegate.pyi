# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias
from ..cef_browser import CefBrowser
from ..cef_client import CefClient
from ..internal.cef_types import CefBrowserSettings, cef_chrome_toolbar_type_t, cef_gesture_command_t
from ..internal.cef_types_runtime import cef_runtime_style_t
from ..views.cef_browser_view import CefBrowserView
from ..views.cef_view_delegate import CefViewDelegate

class CefBrowserViewDelegate(CefViewDelegate):
    """
    Implement this interface to handle BrowserView events. The methods of this
    class will be called on the browser process UI thread unless otherwise
    indicated.
    """

