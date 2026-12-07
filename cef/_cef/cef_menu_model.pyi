# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TypeAlias

from .cef_menu_model_delegate import CefMenuModelDelegate
from .internal.cef_types import cef_menu_color_type_t, cef_menu_item_type_t

class CefMenuModel:
    """
    Supports creation and modification of menus. See cef_menu_id_t for the
    command ids that have default implementations. All user-defined command ids
    should be between MENU_ID_USER_FIRST and MENU_ID_USER_LAST. The methods of
    this class can only be accessed on the browser process the UI thread.
    """

    MenuItemType: TypeAlias = cef_menu_item_type_t

    @staticmethod
    def CreateMenuModel(delegate: CefMenuModelDelegate, /) -> CefMenuModel:
        """
        Create a new MenuModel with the specified |delegate|.
        """

    def IsSubMenu(self, /) -> bool:
        """
        Returns true if this menu is a submenu.
        """

    def Clear(self, /) -> bool:
        """
        Clears the menu. Returns true on success.
        """

    def GetCount(self, /) -> int:
        """
        Returns the number of items in this menu.
        """

    def AddSeparator(self, /) -> bool:
        """
        Add a separator to the menu. Returns true on success.
        """

    def AddItem(self, command_id: int, label: str, /) -> bool:
        """
        Add an item to the menu. Returns true on success.
        """

    def AddCheckItem(self, command_id: int, label: str, /) -> bool:
        """
        Add a check item to the menu. Returns true on success.
        """

    def AddRadioItem(self, command_id: int, label: str, group_id: int, /) -> bool:
        """
        Add a radio item to the menu. Only a single item with the specified
        |group_id| can be checked at a time. Returns true on success.
        """

    def AddSubMenu(self, command_id: int, label: str, /) -> CefMenuModel:
        """
        Add a sub-menu to the menu. The new sub-menu is returned.
        """

    def InsertSeparatorAt(self, index: int, /) -> bool:
        """
        Insert a separator in the menu at the specified |index|. Returns true on
        success.
        """

    def InsertItemAt(self, index: int, command_id: int, label: str, /) -> bool:
        """
        Insert an item in the menu at the specified |index|. Returns true on
        success.
        """

    def InsertCheckItemAt(self, index: int, command_id: int, label: str, /) -> bool:
        """
        Insert a check item in the menu at the specified |index|. Returns true on
        success.
        """

    def InsertRadioItemAt(self, index: int, command_id: int, label: str, group_id: int, /) -> bool:
        """
        Insert a radio item in the menu at the specified |index|. Only a single
        item with the specified |group_id| can be checked at a time. Returns true
        on success.
        """

    def InsertSubMenuAt(self, index: int, command_id: int, label: str, /) -> CefMenuModel:
        """
        Insert a sub-menu in the menu at the specified |index|. The new sub-menu
        is returned.
        """

    def Remove(self, command_id: int, /) -> bool:
        """
        Removes the item with the specified |command_id|. Returns true on success.
        """

    def RemoveAt(self, index: int, /) -> bool:
        """
        Removes the item at the specified |index|. Returns true on success.
        """

    def GetIndexOf(self, command_id: int, /) -> int:
        """
        Returns the index associated with the specified |command_id| or -1 if not
        found due to the command id not existing in the menu.
        """

    def GetCommandIdAt(self, index: int, /) -> int:
        """
        Returns the command id at the specified |index| or -1 if not found due to
        invalid range or the index being a separator.
        """

    def SetCommandIdAt(self, index: int, command_id: int, /) -> bool:
        """
        Sets the command id at the specified |index|. Returns true on success.
        """

    def GetLabel(self, command_id: int, /) -> str:
        """
        Returns the label for the specified |command_id| or empty if not found.
        """

    def GetLabelAt(self, index: int, /) -> str:
        """
        Returns the label at the specified |index| or empty if not found due to
        invalid range or the index being a separator.
        """

    def SetLabel(self, command_id: int, label: str, /) -> bool:
        """
        Sets the label for the specified |command_id|. Returns true on success.
        """

    def SetLabelAt(self, index: int, label: str, /) -> bool:
        """
        Set the label at the specified |index|. Returns true on success.
        """

    def GetType(self, command_id: int, /) -> cef_menu_item_type_t:
        """
        Returns the item type for the specified |command_id|.
        """

    def GetTypeAt(self, index: int, /) -> cef_menu_item_type_t:
        """
        Returns the item type at the specified |index|.
        """

    def GetGroupId(self, command_id: int, /) -> int:
        """
        Returns the group id for the specified |command_id| or -1 if invalid.
        """

    def GetGroupIdAt(self, index: int, /) -> int:
        """
        Returns the group id at the specified |index| or -1 if invalid.
        """

    def SetGroupId(self, command_id: int, group_id: int, /) -> bool:
        """
        Sets the group id for the specified |command_id|. Returns true on success.
        """

    def SetGroupIdAt(self, index: int, group_id: int, /) -> bool:
        """
        Sets the group id at the specified |index|. Returns true on success.
        """

    def GetSubMenu(self, command_id: int, /) -> CefMenuModel | None:
        """
        Returns the submenu for the specified |command_id| or empty if invalid.
        """

    def GetSubMenuAt(self, index: int, /) -> CefMenuModel | None:
        """
        Returns the submenu at the specified |index| or empty if invalid.
        """

    def IsVisible(self, command_id: int, /) -> bool:
        """
        Returns true if the specified |command_id| is visible.
        """

    def IsVisibleAt(self, index: int, /) -> bool:
        """
        Returns true if the specified |index| is visible.
        """

    def SetVisible(self, command_id: int, visible: bool, /) -> bool:
        """
        Change the visibility of the specified |command_id|. Returns true on
        success.
        """

    def SetVisibleAt(self, index: int, visible: bool, /) -> bool:
        """
        Change the visibility at the specified |index|. Returns true on success.
        """

    def IsEnabled(self, command_id: int, /) -> bool:
        """
        Returns true if the specified |command_id| is enabled.
        """

    def IsEnabledAt(self, index: int, /) -> bool:
        """
        Returns true if the specified |index| is enabled.
        """

    def SetEnabled(self, command_id: int, enabled: bool, /) -> bool:
        """
        Change the enabled status of the specified |command_id|. Returns true on
        success.
        """

    def SetEnabledAt(self, index: int, enabled: bool, /) -> bool:
        """
        Change the enabled status at the specified |index|. Returns true on
        success.
        """

    def IsChecked(self, command_id: int, /) -> bool:
        """
        Returns true if the specified |command_id| is checked. Only applies to
        check and radio items.
        """

    def IsCheckedAt(self, index: int, /) -> bool:
        """
        Returns true if the specified |index| is checked. Only applies to check
        and radio items.
        """

    def SetChecked(self, command_id: int, checked: bool, /) -> bool:
        """
        Check the specified |command_id|. Only applies to check and radio items.
        Returns true on success.
        """

    def SetCheckedAt(self, index: int, checked: bool, /) -> bool:
        """
        Check the specified |index|. Only applies to check and radio items.
        Returns true on success.
        """

    def HasAccelerator(self, command_id: int, /) -> bool:
        """
        Returns true if the specified |command_id| has a keyboard accelerator
        assigned.
        """

    def HasAcceleratorAt(self, index: int, /) -> bool:
        """
        Returns true if the specified |index| has a keyboard accelerator assigned.
        """

    def SetAccelerator(
        self,
        command_id: int,
        key_code: int,
        shift_pressed: bool,
        ctrl_pressed: bool,
        alt_pressed: bool,
        /,
    ) -> bool:
        """
        Set the keyboard accelerator for the specified |command_id|. |key_code|
        can be any virtual key or character value. Returns true on success.
        """

    def SetAcceleratorAt(
        self,
        index: int,
        key_code: int,
        shift_pressed: bool,
        ctrl_pressed: bool,
        alt_pressed: bool,
        /,
    ) -> bool:
        """
        Set the keyboard accelerator at the specified |index|. |key_code| can be
        any virtual key or character value. Returns true on success.
        """

    def RemoveAccelerator(self, command_id: int, /) -> bool:
        """
        Remove the keyboard accelerator for the specified |command_id|. Returns
        true on success.
        """

    def RemoveAcceleratorAt(self, index: int, /) -> bool:
        """
        Remove the keyboard accelerator at the specified |index|. Returns true on
        success.
        """

    def GetAccelerator(
        self,
        command_id: int,
        key_code: ctypes.c_int,
        shift_pressed: ctypes.c_bool,
        ctrl_pressed: ctypes.c_bool,
        alt_pressed: ctypes.c_bool,
        /,
    ) -> bool:
        """
        Retrieves the keyboard accelerator for the specified |command_id|. Returns
        true on success.
        """

    def GetAcceleratorAt(
        self,
        index: int,
        key_code: ctypes.c_int,
        shift_pressed: ctypes.c_bool,
        ctrl_pressed: ctypes.c_bool,
        alt_pressed: ctypes.c_bool,
        /,
    ) -> bool:
        """
        Retrieves the keyboard accelerator for the specified |index|. Returns true
        on success.
        """

    def SetColor(self, command_id: int, color_type: cef_menu_color_type_t, color: int, /) -> bool:
        """
        Set the explicit color for |command_id| and |color_type| to |color|.
        Specify a |color| value of 0 to remove the explicit color. If no explicit
        color or default color is set for |color_type| then the system color will
        be used. Returns true on success.
        """

    def SetColorAt(self, index: int, color_type: cef_menu_color_type_t, color: int, /) -> bool:
        """
        Set the explicit color for |command_id| and |index| to |color|. Specify a
        |color| value of 0 to remove the explicit color. Specify an |index| value
        of -1 to set the default color for items that do not have an explicit
        color set. If no explicit color or default color is set for |color_type|
        then the system color will be used. Returns true on success.
        """

    def GetColor(
        self, command_id: int, color_type: cef_menu_color_type_t, color: ctypes.c_uint32, /
    ) -> bool:
        """
        Returns in |color| the color that was explicitly set for |command_id| and
        |color_type|. If a color was not set then 0 will be returned in |color|.
        Returns true on success.
        """

    def GetColorAt(
        self, index: int, color_type: cef_menu_color_type_t, color: ctypes.c_uint32, /
    ) -> bool:
        """
        Returns in |color| the color that was explicitly set for |command_id| and
        |color_type|. Specify an |index| value of -1 to return the default color
        in |color|. If a color was not set then 0 will be returned in |color|.
        Returns true on success.
        """

    def SetFontList(self, command_id: int, font_list: str, /) -> bool:
        """
        Sets the font list for the specified |command_id|. If |font_list| is empty
        the system font will be used. Returns true on success. The format is
        "<FONT_FAMILY_LIST>,[STYLES] <SIZE>", where:
        - FONT_FAMILY_LIST is a comma-separated list of font family names,
        - STYLES is an optional space-separated list of style names
          (case-sensitive "Bold" and "Italic" are supported), and
        - SIZE is an integer font size in pixels with the suffix "px".

        Here are examples of valid font description strings:
        - "Arial, Helvetica, Bold Italic 14px"
        - "Arial, 14px"
        """

    def SetFontListAt(self, index: int, font_list: str, /) -> bool:
        """
        Sets the font list for the specified |index|. Specify an |index| value of
        -1 to set the default font. If |font_list| is empty the system font will
        be used. Returns true on success. The format is
        "<FONT_FAMILY_LIST>,[STYLES] <SIZE>", where:
        - FONT_FAMILY_LIST is a comma-separated list of font family names,
        - STYLES is an optional space-separated list of style names
          (case-sensitive "Bold" and "Italic" are supported), and
        - SIZE is an integer font size in pixels with the suffix "px".

        Here are examples of valid font description strings:
        - "Arial, Helvetica, Bold Italic 14px"
        - "Arial, 14px"
        """
