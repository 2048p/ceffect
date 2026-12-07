# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_frame import CefFrame
from .cef_menu_model import CefMenuModel
from .internal.cef_types import (
    cef_context_menu_edit_state_flags_t,
    cef_context_menu_media_state_flags_t,
    cef_context_menu_media_type_t,
    cef_context_menu_type_flags_t,
    cef_event_flags_t,
    cef_quick_menu_edit_state_flags_t,
)
from .internal.cef_types_wrappers import CefPoint, CefSize

class CefRunContextMenuCallback:
    """
    Callback interface used for continuation of custom context menu display.
    """

    def Continue(self, command_id: int, event_flags: cef_event_flags_t, /) -> None:
        """
        Complete context menu display by selecting the specified |command_id| and
        |event_flags|.
        """

    def Cancel(self, /) -> None:
        """
        Cancel context menu display.
        """

class CefRunQuickMenuCallback:
    """
    Callback interface used for continuation of custom quick menu display.
    """

    def Continue(self, command_id: int, event_flags: cef_event_flags_t, /) -> None:
        """
        Complete quick menu display by selecting the specified |command_id| and
        |event_flags|.
        """

    def Cancel(self, /) -> None:
        """
        Cancel quick menu display.
        """

class CefContextMenuHandler:
    """
    Implement this interface to handle context menu events. The methods of this
    class will be called on the UI thread.
    """

    EventFlags: TypeAlias = cef_event_flags_t
    QuickMenuEditStateFlags: TypeAlias = cef_quick_menu_edit_state_flags_t

    def __init__(self, /) -> None: ...
    def OnBeforeContextMenu(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        params: CefContextMenuParams,
        model: CefMenuModel,
        /,
    ) -> None:
        """
        Called before a context menu is displayed. |params| provides information
        about the context menu state. |model| initially contains the default
        context menu. The |model| can be cleared to show no context menu or
        modified to show a custom menu. Do not keep references to |params| or
        |model| outside of this callback.
        """

    def RunContextMenu(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        params: CefContextMenuParams,
        model: CefMenuModel,
        callback: CefRunContextMenuCallback,
        /,
    ) -> bool:
        """
        Called to allow custom display of the context menu. |params| provides
        information about the context menu state. |model| contains the context
        menu model resulting from OnBeforeContextMenu. For custom display return
        true and execute |callback| either synchronously or asynchronously with
        the selected command ID. For default display return false. Do not keep
        references to |params| or |model| outside of this callback.
        """

    def OnContextMenuCommand(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        params: CefContextMenuParams,
        command_id: int,
        event_flags: cef_event_flags_t,
        /,
    ) -> bool:
        """
        Called to execute a command selected from the context menu. Return true if
        the command was handled or false for the default implementation. See
        cef_menu_id_t for the command ids that have default implementations. All
        user-defined command ids should be between MENU_ID_USER_FIRST and
        MENU_ID_USER_LAST. |params| will have the same values as what was passed
        to OnBeforeContextMenu(). Do not keep a reference to |params| outside of
        this callback.
        """

    def OnContextMenuDismissed(self, browser: CefBrowser, frame: CefFrame, /) -> None:
        """
        Called when the context menu is dismissed irregardless of whether the menu
        was canceled or a command was selected.
        """

    def RunQuickMenu(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        location: CefPoint,
        size: CefSize,
        edit_state_flags: cef_quick_menu_edit_state_flags_t,
        callback: CefRunQuickMenuCallback,
        /,
    ) -> bool:
        """
        Called to allow custom display of the quick menu for a windowless browser.
        |location| is the top left corner of the selected region. |size| is the
        size of the selected region. |edit_state_flags| is a combination of flags
        that represent the state of the quick menu. Return true if the menu will
        be handled and execute |callback| either synchronously or asynchronously
        with the selected command ID. Return false to cancel the menu.
        """

    def OnQuickMenuCommand(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        command_id: int,
        event_flags: cef_event_flags_t,
        /,
    ) -> bool:
        """
        Called to execute a command selected from the quick menu for a windowless
        browser. Return true if the command was handled or false for the default
        implementation. See cef_menu_id_t for command IDs that have default
        implementations.
        """

    def OnQuickMenuDismissed(self, browser: CefBrowser, frame: CefFrame, /) -> None:
        """
        Called when the quick menu for a windowless browser is dismissed
        irregardless of whether the menu was canceled or a command was selected.
        """

class CefContextMenuParams:
    """
    Provides information about the context menu state. The methods of this class
    can only be accessed on browser process the UI thread.
    """

    TypeFlags: TypeAlias = cef_context_menu_type_flags_t
    MediaType: TypeAlias = cef_context_menu_media_type_t
    MediaStateFlags: TypeAlias = cef_context_menu_media_state_flags_t
    EditStateFlags: TypeAlias = cef_context_menu_edit_state_flags_t

    def GetXCoord(self, /) -> int:
        """
        Returns the X coordinate of the mouse where the context menu was invoked.
        Coords are relative to the associated RenderView's origin.
        """

    def GetYCoord(self, /) -> int:
        """
        Returns the Y coordinate of the mouse where the context menu was invoked.
        Coords are relative to the associated RenderView's origin.
        """

    def GetTypeFlags(self, /) -> cef_context_menu_type_flags_t:
        """
        Returns flags representing the type of node that the context menu was
        invoked on.
        """

    def GetLinkUrl(self, /) -> str:
        """
        Returns the URL of the link, if any, that encloses the node that the
        context menu was invoked on.
        """

    def GetUnfilteredLinkUrl(self, /) -> str:
        """
        Returns the link URL, if any, to be used ONLY for "copy link address". We
        don't validate this field in the frontend process.
        """

    def GetSourceUrl(self, /) -> str:
        """
        Returns the source URL, if any, for the element that the context menu was
        invoked on. Example of elements with source URLs are img, audio, and
        video.
        """

    def HasImageContents(self, /) -> bool:
        """
        Returns true if the context menu was invoked on an image which has
        non-empty contents.
        """

    def GetTitleText(self, /) -> str:
        """
        Returns the title text or the alt text if the context menu was invoked on
        an image.
        """

    def GetPageUrl(self, /) -> str:
        """
        Returns the URL of the top level page that the context menu was invoked
        on.
        """

    def GetFrameUrl(self, /) -> str:
        """
        Returns the URL of the subframe that the context menu was invoked on.
        """

    def GetFrameCharset(self, /) -> str:
        """
        Returns the character encoding of the subframe that the context menu was
        invoked on.
        """

    def GetMediaType(self, /) -> cef_context_menu_media_type_t:
        """
        Returns the type of context node that the context menu was invoked on.
        """

    def GetMediaStateFlags(self, /) -> cef_context_menu_media_state_flags_t:
        """
        Returns flags representing the actions supported by the media element, if
        any, that the context menu was invoked on.
        """

    def GetSelectionText(self, /) -> str:
        """
        Returns the text of the selection, if any, that the context menu was
        invoked on.
        """

    def GetMisspelledWord(self, /) -> str:
        """
        Returns the text of the misspelled word, if any, that the context menu was
        invoked on.
        """

    def GetDictionarySuggestions(self, suggestions: list[str], /) -> bool:
        """
        Returns true if suggestions exist, false otherwise. Fills in |suggestions|
        from the spell check service for the misspelled word if there is one.
        """

    def IsEditable(self, /) -> bool:
        """
        Returns true if the context menu was invoked on an editable node.
        """

    def IsSpellCheckEnabled(self, /) -> bool:
        """
        Returns true if the context menu was invoked on an editable node where
        spell-check is enabled.
        """

    def GetEditStateFlags(self, /) -> cef_context_menu_edit_state_flags_t:
        """
        Returns flags representing the actions supported by the editable node, if
        any, that the context menu was invoked on.
        """

    def IsCustomMenu(self, /) -> bool:
        """
        Returns true if the context menu contains items specified by the renderer
        process.
        """
