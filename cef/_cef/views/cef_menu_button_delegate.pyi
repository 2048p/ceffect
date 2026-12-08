# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types_wrappers import CefPoint
from ..views.cef_button_delegate import CefButtonDelegate
from ..views.cef_menu_button import CefMenuButton

class CefMenuButtonPressedLock:
    """
    MenuButton pressed lock is released when this object is destroyed.
    """

class CefMenuButtonDelegate(CefButtonDelegate):
    """
    Implement this interface to handle MenuButton events. The methods of this
    class will be called on the browser process UI thread unless otherwise
    indicated.
    """

    def __init__(self, /) -> None: ...
    def OnMenuButtonPressed(
        self, menu_button: CefMenuButton, screen_point: CefPoint, button_pressed_lock: CefMenuButtonPressedLock, /
    ) -> None:
        """
        Called when |button| is pressed. Call CefMenuButton::ShowMenu() to show a
        popup menu at |screen_point|. When showing a custom popup such as a window
        keep a reference to |button_pressed_lock| until the popup is hidden to
        maintain the pressed button state.
        """
