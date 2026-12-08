# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types import cef_text_field_commands_t, cef_text_style_t
from ..internal.cef_types_wrappers import CefRange
from ..views.cef_textfield_delegate import CefTextfieldDelegate
from ..views.cef_view import CefView

class CefTextfield(CefView):
    """
    A Textfield supports editing of text. This control is custom rendered with
    no platform-specific code. Methods must be called on the browser process UI
    thread unless otherwise indicated.
    """

    @staticmethod
    def CreateTextfield(delegate: CefTextfieldDelegate | None, /) -> CefTextfield:
        """
        Create a new Textfield.
        """

    def SetPasswordInput(self, password_input: bool, /) -> None:
        """
        Sets whether the text will be displayed as asterisks.
        """

    def IsPasswordInput(self, /) -> bool:
        """
        Returns true if the text will be displayed as asterisks.
        """

    def SetReadOnly(self, read_only: bool, /) -> None:
        """
        Sets whether the text will read-only.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the text is read-only.
        """

    def GetText(self, /) -> str:
        """
        Returns the currently displayed text.
        """

    def SetText(self, text: str, /) -> None:
        """
        Sets the contents to |text|. The cursor will be moved to end of the text
        if the current position is outside of the text range.
        """

    def AppendText(self, text: str, /) -> None:
        """
        Appends |text| to the previously-existing text.
        """

    def InsertOrReplaceText(self, text: str, /) -> None:
        """
        Inserts |text| at the current cursor position replacing any selected text.
        """

    def HasSelection(self, /) -> bool:
        """
        Returns true if there is any selected text.
        """

    def GetSelectedText(self, /) -> str:
        """
        Returns the currently selected text.
        """

    def SelectAll(self, reversed: bool, /) -> None:
        """
        Selects all text. If |reversed| is true the range will end at the logical
        beginning of the text; this generally shows the leading portion of text
        that overflows its display area.
        """

    def ClearSelection(self, /) -> None:
        """
        Clears the text selection and sets the caret to the end.
        """

    def GetSelectedRange(self, /) -> CefRange:
        """
        Returns the selected logical text range.
        """

    def SelectRange(self, range: CefRange, /) -> None:
        """
        Selects the specified logical text range.
        """

    def GetCursorPosition(self, /) -> int:
        """
        Returns the current cursor position.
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

    def ApplyTextColor(self, color: int, range: CefRange, /) -> None:
        """
        Applies |color| to the specified |range| without changing the default
        color. If |range| is empty the color will be set on the complete text
        contents.
        """

    def ApplyTextStyle(self, style: cef_text_style_t, add: bool, range: CefRange, /) -> None:
        """
        Applies |style| to the specified |range| without changing the default
        style. If |add| is true the style will be added, otherwise the style will
        be removed. If |range| is empty the style will be set on the complete text
        contents.
        """

    def IsCommandEnabled(self, command_id: cef_text_field_commands_t, /) -> bool:
        """
        Returns true if the action associated with the specified command id is
        enabled. See additional comments on ExecuteCommand().
        """

    def ExecuteCommand(self, command_id: cef_text_field_commands_t, /) -> None:
        """
        Performs the action associated with the specified command id.
        """

    def ClearEditHistory(self, /) -> None:
        """
        Clears Edit history.
        """

    def SetPlaceholderText(self, text: str, /) -> None:
        """
        Sets the placeholder text that will be displayed when the Textfield is
        empty.
        """

    def GetPlaceholderText(self, /) -> str:
        """
        Returns the placeholder text that will be displayed when the Textfield is
        empty.
        """

    def SetAccessibleName(self, name: str, /) -> None:
        """
        Set the accessible name that will be exposed to assistive technology (AT).
        """
