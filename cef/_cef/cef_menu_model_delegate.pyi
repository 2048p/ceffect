# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_menu_model import CefMenuModel
from .internal.cef_string_wrappers import CefString
from .internal.cef_types import cef_event_flags_t
from .internal.cef_types_wrappers import CefPoint

class CefMenuModelDelegate:
    """
    Implement this interface to handle menu model events. The methods of this
    class will be called on the browser process UI thread unless otherwise
    indicated.
    """

    def __init__(self, /) -> None: ...
    def ExecuteCommand(
        self, menu_model: CefMenuModel, command_id: int, event_flags: cef_event_flags_t, /
    ) -> None:
        """
        Perform the action associated with the specified |command_id| and
        optional |event_flags|.
        """

    def MouseOutsideMenu(self, menu_model: CefMenuModel, screen_point: CefPoint, /) -> None:
        """
        Called when the user moves the mouse outside the menu and over the owning
        window.
        """

    def UnhandledOpenSubmenu(self, menu_model: CefMenuModel, is_rtl: bool, /) -> None:
        """
        Called on unhandled open submenu keyboard commands. |is_rtl| will be true
        if the menu is displaying a right-to-left language.
        """

    def UnhandledCloseSubmenu(self, menu_model: CefMenuModel, is_rtl: bool, /) -> None:
        """
        Called on unhandled close submenu keyboard commands. |is_rtl| will be true
        if the menu is displaying a right-to-left language.
        """

    def MenuWillShow(self, menu_model: CefMenuModel, /) -> None:
        """
        The menu is about to show.
        """

    def MenuClosed(self, menu_model: CefMenuModel, /) -> None:
        """
        The menu has closed.
        """

    def FormatLabel(self, menu_model: CefMenuModel, label: CefString, /) -> bool:
        """
        Optionally modify a menu item label. Return true if |label| was modified.
        """
