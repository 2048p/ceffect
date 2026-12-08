# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_audio_handler import CefAudioHandler
from .cef_browser import CefBrowser
from .cef_command_handler import CefCommandHandler
from .cef_context_menu_handler import CefContextMenuHandler
from .cef_dialog_handler import CefDialogHandler
from .cef_display_handler import CefDisplayHandler
from .cef_download_handler import CefDownloadHandler
from .cef_drag_handler import CefDragHandler
from .cef_find_handler import CefFindHandler
from .cef_focus_handler import CefFocusHandler
from .cef_frame import CefFrame
from .cef_frame_handler import CefFrameHandler
from .cef_jsdialog_handler import CefJSDialogHandler
from .cef_keyboard_handler import CefKeyboardHandler
from .cef_life_span_handler import CefLifeSpanHandler
from .cef_load_handler import CefLoadHandler
from .cef_permission_handler import CefPermissionHandler
from .cef_print_handler import CefPrintHandler
from .cef_process_message import CefProcessMessage
from .cef_render_handler import CefRenderHandler
from .cef_request_handler import CefRequestHandler
from .internal.cef_types import cef_process_id_t

class CefClient:
    """
    Implement this interface to provide handler implementations.
    """

    def __init__(self, /) -> None: ...
    def GetAudioHandler(self, /) -> CefAudioHandler | None:
        """
        Return the handler for audio rendering events.
        """

    def GetCommandHandler(self, /) -> CefCommandHandler | None:
        """
        Return the handler for commands. If no handler is provided the default
        implementation will be used.
        """

    def GetContextMenuHandler(self, /) -> CefContextMenuHandler | None:
        """
        Return the handler for context menus. If no handler is provided the
        default implementation will be used.
        """

    def GetDialogHandler(self, /) -> CefDialogHandler | None:
        """
        Return the handler for dialogs. If no handler is provided the default
        implementation will be used.
        """

    def GetDisplayHandler(self, /) -> CefDisplayHandler | None:
        """
        Return the handler for browser display state events.
        """

    def GetDownloadHandler(self, /) -> CefDownloadHandler | None:
        """
        Return the handler for download events. If no handler is returned
        downloads will not be allowed.
        """

    def GetDragHandler(self, /) -> CefDragHandler | None:
        """
        Return the handler for drag events.
        """

    def GetFindHandler(self, /) -> CefFindHandler | None:
        """
        Return the handler for find result events.
        """

    def GetFocusHandler(self, /) -> CefFocusHandler | None:
        """
        Return the handler for focus events.
        """

    def GetFrameHandler(self, /) -> CefFrameHandler | None:
        """
        Return the handler for events related to CefFrame lifespan. This method
        will be called once during CefBrowser creation and the result will be
        cached for performance reasons.
        """

    def GetPermissionHandler(self, /) -> CefPermissionHandler | None:
        """
        Return the handler for permission requests.
        """

    def GetJSDialogHandler(self, /) -> CefJSDialogHandler | None:
        """
        Return the handler for JavaScript dialogs. If no handler is provided the
        default implementation will be used.
        """

    def GetKeyboardHandler(self, /) -> CefKeyboardHandler | None:
        """
        Return the handler for keyboard events.
        """

    def GetLifeSpanHandler(self, /) -> CefLifeSpanHandler | None:
        """
        Return the handler for browser life span events.
        """

    def GetLoadHandler(self, /) -> CefLoadHandler | None:
        """
        Return the handler for browser load status events.
        """

    def GetPrintHandler(self, /) -> CefPrintHandler | None:
        """
        Return the handler for printing on Linux. If a print handler is not
        provided then printing will not be supported on the Linux platform.
        """

    def GetRenderHandler(self, /) -> CefRenderHandler | None:
        """
        Return the handler for off-screen rendering events.
        """

    def GetRequestHandler(self, /) -> CefRequestHandler | None:
        """
        Return the handler for browser request events.
        """

    def OnProcessMessageReceived(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        source_process: cef_process_id_t,
        message: CefProcessMessage,
        /,
    ) -> bool:
        """
        Called when a new message is received from a different process. Return
        true if the message was handled or false otherwise.  It is safe to keep a
        reference to |message| outside of this callback.
        """
