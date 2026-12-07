# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

from .cef_browser import CefBrowser
from .internal.cef_types import CefKeyEvent

class CefKeyboardHandler:
    """
    Implement this interface to handle events related to keyboard input. The
    methods of this class will be called on the UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnPreKeyEvent(
        self,
        browser: CefBrowser,
        event: CefKeyEvent,
        os_event: int | None,
        is_keyboard_shortcut: ctypes.c_bool,
        /,
    ) -> bool:
        """
        Called before a keyboard event is sent to the renderer. |event| contains
        information about the keyboard event. |os_event| is the operating system
        event message, if any. Return true if the event was handled or false
        otherwise. If the event will be handled in OnKeyEvent() as a keyboard
        shortcut set |is_keyboard_shortcut| to true and return false.
        """

    def OnKeyEvent(self, browser: CefBrowser, event: CefKeyEvent, os_event: int | None, /) -> bool:
        """
        Called after the renderer and JavaScript in the page has had a chance to
        handle the event. |event| contains information about the keyboard event.
        |os_event| is the operating system event message, if any. Return true if
        the keyboard event was handled or false otherwise.
        """
