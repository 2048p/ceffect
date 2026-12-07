# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_drag_data import CefDragData
from .internal.cef_types import CefScreenInfo, cef_drag_operations_mask_t, cef_paint_element_type_t
from .internal.cef_types_wrappers import CefRect

class CefRenderHandler:
    """
    Implement this interface to handle events when window rendering is disabled.
    The methods of this class will be called on the UI thread.
    """

    DragOperation: TypeAlias = cef_drag_operations_mask_t
    DragOperationsMask: TypeAlias = cef_drag_operations_mask_t
    PaintElementType: TypeAlias = cef_paint_element_type_t
    RectList: TypeAlias = list[CefRect]

    def __init__(self, /) -> None: ...
    def GetRootScreenRect(self, browser: CefBrowser, rect: CefRect, /) -> bool:
        """
        Called to retrieve the root window rectangle in screen DIP coordinates.
        Return true if the rectangle was provided. If this method returns false
        the rectangle from GetViewRect will be used.
        """

    def GetViewRect(self, browser: CefBrowser, rect: CefRect, /) -> None:
        """
        Called to retrieve the view rectangle in screen DIP coordinates. This
        method must always provide a non-empty rectangle.
        """

    def GetScreenPoint(
        self,
        browser: CefBrowser,
        viewX: int,
        viewY: int,
        screenX: ctypes.c_int,
        screenY: ctypes.c_int,
        /,
    ) -> bool:
        """
        Called to retrieve the translation from view DIP coordinates to screen
        coordinates. Windows/Linux should provide screen device (pixel)
        coordinates and MacOS should provide screen DIP coordinates. Return true
        if the requested coordinates were provided.
        """

    def GetScreenInfo(self, browser: CefBrowser, screen_info: CefScreenInfo, /) -> bool:
        """
        Called to allow the client to fill in the CefScreenInfo object with
        appropriate values. Return true if the |screen_info| structure has been
        modified.

        If the screen info rectangle is left empty the rectangle from GetViewRect
        will be used. If the rectangle is still empty or invalid popups may not be
        drawn correctly.
        """

    def OnPopupShow(self, browser: CefBrowser, show: bool, /) -> None:
        """
        Called when the browser wants to show or hide the popup widget. The popup
        should be shown if |show| is true and hidden if |show| is false.
        """

    def OnPopupSize(self, browser: CefBrowser, rect: CefRect, /) -> None:
        """
        Called when the browser wants to move or resize the popup widget. |rect|
        contains the new location and size in view coordinates.
        """

    def OnPaint(
        self,
        browser: CefBrowser,
        type: cef_paint_element_type_t,
        dirtyRects: list[CefRect],
        buffer: memoryview,
        width: int,
        height: int,
        /,
    ) -> None:
        """
        Called when an element should be painted. Pixel values passed to this
        method are scaled relative to view coordinates based on the value of
        CefScreenInfo.device_scale_factor returned from GetScreenInfo. |type|
        indicates whether the element is the view or the popup widget. |buffer|
        contains the pixel data for the whole image. |dirtyRects| contains the set
        of rectangles in pixel coordinates that need to be repainted. |buffer|
        will be |width|*|height|*4 bytes in size and represents a BGRA image with
        an upper-left origin. This method is only called when
        CefWindowInfo::shared_texture_enabled is set to false.
        """

    def StartDragging(
        self,
        browser: CefBrowser,
        drag_data: CefDragData,
        allowed_ops: cef_drag_operations_mask_t,
        x: int,
        y: int,
        /,
    ) -> bool:
        """
        Called when the user starts dragging content in the web view. Contextual
        information about the dragged content is supplied by |drag_data|.
        (|x|, |y|) is the drag start location in screen coordinates.
        OS APIs that run a system message loop may be used within the
        StartDragging call.

        Return false to abort the drag operation. Don't call any of
        CefBrowserHost::DragSource*Ended* methods after returning false.

        Return true to handle the drag operation. Call
        CefBrowserHost::DragSourceEndedAt and DragSourceSystemDragEnded either
        synchronously or asynchronously to inform the web view that the drag
        operation has ended.
        """

    def UpdateDragCursor(
        self, browser: CefBrowser, operation: cef_drag_operations_mask_t, /
    ) -> None:
        """
        Called when the web view wants to update the mouse cursor during a
        drag & drop operation. |operation| describes the allowed operation
        (none, move, copy, link).
        """

    def OnScrollOffsetChanged(self, browser: CefBrowser, x: float, y: float, /) -> None:
        """
        Called when the scroll offset has changed.
        """
