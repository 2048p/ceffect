# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_browser import CefBrowser
from .internal.cef_types import cef_focus_source_t

class CefFocusHandler:
    """
    Implement this interface to handle events related to focus. The methods of
    this class will be called on the UI thread.
    """

    FocusSource: TypeAlias = cef_focus_source_t

    def __init__(self, /) -> None: ...
    def OnTakeFocus(self, browser: CefBrowser, next: bool, /) -> None:
        """
        Called when the browser component is about to loose focus. For instance,
        if focus was on the last HTML element and the user pressed the TAB key.
        |next| will be true if the browser is giving focus to the next component
        and false if the browser is giving focus to the previous component.
        """

    def OnSetFocus(self, browser: CefBrowser, source: cef_focus_source_t, /) -> bool:
        """
        Called when the browser component is requesting focus. |source| indicates
        where the focus request is originating from. Return false to allow the
        focus to be set or true to cancel setting the focus.
        """

    def OnGotFocus(self, browser: CefBrowser, /) -> None:
        """
        Called when the browser component has received focus.
        """
