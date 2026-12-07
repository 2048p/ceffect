# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .internal.cef_types import (
    cef_chrome_page_action_icon_type_t,
    cef_chrome_toolbar_button_type_t,
    cef_window_open_disposition_t,
)

class CefCommandHandler:
    """
    Implement this interface to handle events related to commands. The methods
    of this class will be called on the UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnChromeCommand(
        self, browser: CefBrowser, command_id: int, disposition: cef_window_open_disposition_t, /
    ) -> bool:
        """
        Called to execute a Chrome command triggered via menu selection or
        keyboard shortcut. Use the cef_id_for_command_id_name()
        function for version-safe mapping of command IDC names from
        cef_command_ids.h to version-specific numerical |command_id| values.
        |disposition| provides information about the intended command target.
        Return true if the command was handled or false for the default
        implementation. For context menu commands this will be called after
        CefContextMenuHandler::OnContextMenuCommand. Only used with Chrome style.
        """

    def IsChromeAppMenuItemVisible(self, browser: CefBrowser, command_id: int, /) -> bool:
        """
        Called to check if a Chrome app menu item should be visible. Use the
        cef_id_for_command_id_name() function for version-safe mapping of command
        IDC names from cef_command_ids.h to version-specific numerical
        |command_id| values. Only called for menu items that would be visible by
        default. Only used with Chrome style.
        """

    def IsChromeAppMenuItemEnabled(self, browser: CefBrowser, command_id: int, /) -> bool:
        """
        Called to check if a Chrome app menu item should be enabled. Use the
        cef_id_for_command_id_name() function for version-safe mapping of command
        IDC names from cef_command_ids.h to version-specific numerical
        |command_id| values. Only called for menu items that would be enabled by
        default. Only used with Chrome style.
        """

    def IsChromePageActionIconVisible(
        self, icon_type: cef_chrome_page_action_icon_type_t, /
    ) -> bool:
        """
        Called during browser creation to check if a Chrome page action icon
        should be visible. Only called for icons that would be visible by default.
        Only used with Chrome style.
        """

    def IsChromeToolbarButtonVisible(
        self, button_type: cef_chrome_toolbar_button_type_t, /
    ) -> bool:
        """
        Called during browser creation to check if a Chrome toolbar button
        should be visible. Only called for buttons that would be visible by
        default. Only used with Chrome style.
        """
