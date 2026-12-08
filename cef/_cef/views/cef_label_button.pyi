# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..cef_image import CefImage
from ..internal.cef_types import cef_button_state_t, cef_horizontal_alignment_t
from ..internal.cef_types_wrappers import CefSize
from ..views.cef_button import CefButton
from ..views.cef_button_delegate import CefButtonDelegate
from ..views.cef_menu_button import CefMenuButton

class CefLabelButton(CefButton):
    """
    LabelButton is a button with optional text and/or icon. Methods must be
    called on the browser process UI thread unless otherwise indicated.
    """

    @staticmethod
    def CreateLabelButton(delegate: CefButtonDelegate, text: str, /) -> CefLabelButton:
        """
        Create a new LabelButton. A |delegate| must be provided to handle the
        button click. |text| will be shown on the LabelButton and used as the
        default accessible name.
        """

    def AsMenuButton(self, /) -> CefMenuButton | None:
        """
        Returns this LabelButton as a MenuButton or NULL if this is not a
        MenuButton.
        """

    def SetText(self, text: str, /) -> None:
        """
        Sets the text shown on the LabelButton. By default |text| will also be
        used as the accessible name.
        """

    def GetText(self, /) -> str:
        """
        Returns the text shown on the LabelButton.
        """

    def SetImage(self, button_state: cef_button_state_t, image: CefImage | None, /) -> None:
        """
        Sets the image shown for |button_state|. When this Button is drawn if no
        image exists for the current state then the image for
        CEF_BUTTON_STATE_NORMAL, if any, will be shown.
        """

    def GetImage(self, button_state: cef_button_state_t, /) -> CefImage | None:
        """
        Returns the image shown for |button_state|. If no image exists for that
        state then the image for CEF_BUTTON_STATE_NORMAL will be returned.
        """

    def SetTextColor(self, for_state: cef_button_state_t, color: int, /) -> None:
        """
        Sets the text color shown for the specified button |for_state| to |color|.
        """

    def SetEnabledTextColors(self, color: int, /) -> None:
        """
        Sets the text colors shown for the non-disabled states to |color|.
        """

    def SetFontList(self, font_list: str, /) -> None:
        """
        Sets the font list. The format is "<FONT_FAMILY_LIST>,[STYLES] <SIZE>",
        where:
        - FONT_FAMILY_LIST is a comma-separated list of font family names,
        - STYLES is an optional space-separated list of style names
          (case-sensitive "Bold" and "Italic" are supported), and
        - SIZE is an integer font size in pixels with the suffix "px".

        Here are examples of valid font description strings:
        - "Arial, Helvetica, Bold Italic 14px"
        - "Arial, 14px"
        """

    def SetHorizontalAlignment(self, alignment: cef_horizontal_alignment_t, /) -> None:
        """
        Sets the horizontal alignment; reversed in RTL. Default is
        CEF_HORIZONTAL_ALIGNMENT_CENTER.
        """

    def SetMinimumSize(self, size: CefSize, /) -> None:
        """
        Reset the minimum size of this LabelButton to |size|.
        """

    def SetMaximumSize(self, size: CefSize, /) -> None:
        """
        Reset the maximum size of this LabelButton to |size|.
        """
