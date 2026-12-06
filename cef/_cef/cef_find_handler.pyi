# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .internal.cef_types_wrappers import CefRect

class CefFindHandler:
    """
    Implement this interface to handle events related to find results. The
    methods of this class will be called on the UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnFindResult(
        self,
        browser: CefBrowser,
        identifier: int,
        count: int,
        selectionRect: CefRect,
        activeMatchOrdinal: int,
        finalUpdate: bool,
        /,
    ) -> None:
        """
        Called to report find results returned by CefBrowserHost::Find().
        |identifer| is a unique incremental identifier for the currently active
        search, |count| is the number of matches currently identified,
        |selectionRect| is the location of where the match was found (in window
        coordinates), |activeMatchOrdinal| is the current position in the search
        results, and |finalUpdate| is true if this is the last find notification.
        """
