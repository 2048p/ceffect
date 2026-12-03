# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..cef_image import CefImage
from ..cef_menu_model import CefMenuModel
from ..internal.cef_types import cef_menu_anchor_position_t
from ..internal.cef_types_runtime import cef_runtime_style_t
from ..internal.cef_types_wrappers import CefDraggableRegion, CefPoint, CefRect, CefSize
from ..views.cef_browser_view import CefBrowserView
from ..views.cef_display import CefDisplay
from ..views.cef_panel import CefPanel
from ..views.cef_view import CefView
from ..views.cef_window_delegate import CefWindowDelegate

class CefWindow(CefPanel):
    """
    A Window is a top-level Window/widget in the Views hierarchy. By default it
    will have a non-client area with title bar, icon and buttons that supports
    moving and resizing. All size and position values are in density independent
    pixels (DIP) unless otherwise indicated. Methods must be called on the
    browser process UI thread unless otherwise indicated.
    """

    @staticmethod
    def CreateTopLevelWindow(delegate: CefWindowDelegate | None, /) -> CefWindow:
        """
        Create a new Window.
        """

    def Show(self, /) -> None:
        """
        Show the Window.
        """

    def ShowAsBrowserModalDialog(self, browser_view: CefBrowserView | None, /) -> None:
        """
        Show the Window as a browser modal dialog relative to |browser_view|. A
        parent Window must be returned via CefWindowDelegate::GetParentWindow()
        and |browser_view| must belong to that parent Window. While this Window is
        visible, |browser_view| will be disabled while other controls in the
        parent Window remain enabled. Navigating or destroying the |browser_view|
        will close this Window automatically. Alternately, use Show() and return
        true from CefWindowDelegate::IsWindowModalDialog() for a window modal
        dialog where all controls in the parent Window are disabled.
        """

    def Hide(self, /) -> None:
        """
        Hide the Window.
        """

    def CenterWindow(self, size: CefSize, /) -> None:
        """
        Sizes the Window to |size| and centers it in the current display.
        """

    def Close(self, /) -> None:
        """
        Close the Window.
        """

    def IsClosed(self, /) -> bool:
        """
        Returns true if the Window has been closed.
        """

    def Activate(self, /) -> None:
        """
        Activate the Window, assuming it already exists and is visible.
        """

    def Deactivate(self, /) -> None:
        """
        Deactivate the Window, making the next Window in the Z order the active
        Window.
        """

    def IsActive(self, /) -> bool:
        """
        Returns whether the Window is the currently active Window.
        """

    def BringToTop(self, /) -> None:
        """
        Bring this Window to the top of other Windows in the Windowing system.
        """

    def SetAlwaysOnTop(self, on_top: bool, /) -> None:
        """
        Set the Window to be on top of other Windows in the Windowing system.
        """

    def IsAlwaysOnTop(self, /) -> bool:
        """
        Returns whether the Window has been set to be on top of other Windows in
        the Windowing system.
        """

