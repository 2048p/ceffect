# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from .cef_callback import CefCompletionCallback
from .internal.cef_types import CefCookie

class CefCookieManager:
    """
    Class used for managing cookies. The methods of this class may be called on
    any thread unless otherwise indicated.
    """

    @staticmethod
    def GetGlobalManager(callback: CefCompletionCallback | None, /) -> CefCookieManager:
        """
        Returns the global cookie manager. By default data will be stored at
        cef_settings_t.cache_path if specified or in memory otherwise. If
        |callback| is non-NULL it will be executed asnychronously on the UI thread
        after the manager's storage has been initialized. Using this method is
        equivalent to calling
        CefRequestContext::GetGlobalContext()->GetDefaultCookieManager().
        """

