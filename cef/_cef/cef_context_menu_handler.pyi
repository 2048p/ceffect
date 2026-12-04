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
        self, browser: CefBrowser, frame: CefFrame, params: CefContextMenuParams, model: CefMenuModel, /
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

