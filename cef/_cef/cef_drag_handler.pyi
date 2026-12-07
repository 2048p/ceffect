# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_drag_data import CefDragData
from .cef_frame import CefFrame
from .internal.cef_types import cef_drag_operations_mask_t
from .internal.cef_types_wrappers import CefDraggableRegion

class CefDragHandler:
    """
    Implement this interface to handle events related to dragging. The methods
    of this class will be called on the UI thread.
    """

    DragOperationsMask: TypeAlias = cef_drag_operations_mask_t

    def __init__(self, /) -> None: ...
    def OnDragEnter(
        self, browser: CefBrowser, dragData: CefDragData, mask: cef_drag_operations_mask_t, /
    ) -> bool:
        """
        Called when an external drag event enters the browser window. |dragData|
        contains the drag event data and |mask| represents the type of drag
        operation. Return false for default drag handling behavior or true to
        cancel the drag event.
        """

    def OnDraggableRegionsChanged(
        self, browser: CefBrowser, frame: CefFrame, regions: list[CefDraggableRegion], /
    ) -> None:
        """
        Called whenever draggable regions for the browser window change. These can
        be specified using the '-webkit-app-region: drag/no-drag' CSS-property. If
        draggable regions are never defined in a document this method will also
        never be called. If the last draggable region is removed from a document
        this method will be called with an empty vector.
        """
