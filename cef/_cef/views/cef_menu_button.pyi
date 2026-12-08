# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..cef_menu_model import CefMenuModel
from ..internal.cef_types import cef_menu_anchor_position_t
from ..internal.cef_types_wrappers import CefPoint
from ..views.cef_label_button import CefLabelButton
from ..views.cef_menu_button_delegate import CefMenuButtonDelegate

class CefMenuButton(CefLabelButton):
    """
    MenuButton is a button with optional text, icon and/or menu marker that
    shows a menu when clicked with the left mouse button. All size and position
    values are in density independent pixels (DIP) unless otherwise indicated.
    Methods must be called on the browser process UI thread unless otherwise
    indicated.
    """

    @staticmethod
    def CreateMenuButton(delegate: CefMenuButtonDelegate, text: str, /) -> CefMenuButton:
        """
        Create a new MenuButton. A |delegate| must be provided to call ShowMenu()
        when the button is clicked. |text| will be shown on the MenuButton and
        used as the default accessible name. If |with_frame| is true the button
        will have a visible frame at all times, center alignment, additional
        padding and a default minimum size of 70x33 DIP. If |with_frame| is false
        the button will only have a visible frame on hover/press, left alignment,
        less padding and no default minimum size.
        """

    def ShowMenu(
        self, menu_model: CefMenuModel, screen_point: CefPoint, anchor_position: cef_menu_anchor_position_t, /
    ) -> None:
        """
        Show a menu with contents |menu_model|. |screen_point| specifies the menu
        position in screen coordinates. |anchor_position| specifies how the menu
        will be anchored relative to |screen_point|. This method should be called
        from CefMenuButtonDelegate::OnMenuButtonPressed().
        """

    def TriggerMenu(self, /) -> None:
        """
        Show the menu for this button. Results in a call to
        CefMenuButtonDelegate::OnMenuButtonPressed().
        """
