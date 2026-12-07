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

    def Maximize(self, /) -> None:
        """
        Maximize the Window.
        """

    def Minimize(self, /) -> None:
        """
        Minimize the Window.
        """

    def Restore(self, /) -> None:
        """
        Restore the Window.
        """

    def SetFullscreen(self, fullscreen: bool, /) -> None:
        """
        Set fullscreen Window state. The
        CefWindowDelegate::OnWindowFullscreenTransition method will be called
        during the fullscreen transition for notification purposes.
        """

    def IsMaximized(self, /) -> bool:
        """
        Returns true if the Window is maximized.
        """

    def IsMinimized(self, /) -> bool:
        """
        Returns true if the Window is minimized.
        """

    def IsFullscreen(self, /) -> bool:
        """
        Returns true if the Window is fullscreen.
        """

    def GetFocusedView(self, /) -> CefView | None:
        """
        Returns the View that currently has focus in this Window, or nullptr if no
        View currently has focus. A Window may have a focused View even if it is
        not currently active. Any focus changes while a Window is not active may
        be applied after that Window next becomes active.
        """

    def SetTitle(self, title: str, /) -> None:
        """
        Set the Window title.
        """

    def GetTitle(self, /) -> str:
        """
        Get the Window title.
        """

    def SetWindowIcon(self, image: CefImage, /) -> None:
        """
        Set the Window icon. This should be a 16x16 icon suitable for use in the
        Windows's title bar.
        """

    def GetWindowIcon(self, /) -> CefImage | None:
        """
        Get the Window icon.
        """

    def SetWindowAppIcon(self, image: CefImage, /) -> None:
        """
        Set the Window App icon. This should be a larger icon for use in the host
        environment app switching UI. On Windows, this is the ICON_BIG used in
        Alt-Tab list and Windows taskbar. The Window icon will be used by default
        if no Window App icon is specified.
        """

    def GetWindowAppIcon(self, /) -> CefImage | None:
        """
        Get the Window App icon.
        """

    def ShowMenu(
        self,
        menu_model: CefMenuModel,
        screen_point: CefPoint,
        anchor_position: cef_menu_anchor_position_t,
        /,
    ) -> None:
        """
        Show a menu with contents |menu_model|. |screen_point| specifies the menu
        position in screen coordinates. |anchor_position| specifies how the menu
        will be anchored relative to |screen_point|.
        """

    def CancelMenu(self, /) -> None:
        """
        Cancel the menu that is currently showing, if any.
        """

    def GetDisplay(self, /) -> CefDisplay | None:
        """
        Returns the Display that most closely intersects the bounds of this
        Window. May return NULL if this Window is not currently displayed.
        """

    def GetClientAreaBoundsInScreen(self, /) -> CefRect:
        """
        Returns the bounds (size and position) of this Window's client area.
        Position is in screen coordinates.
        """

    def SetDraggableRegions(self, regions: list[CefDraggableRegion], /) -> None:
        """
        Set the regions where mouse events will be intercepted by this Window to
        support drag operations. Call this method with an empty vector to clear
        the draggable regions. The draggable region bounds should be in window
        coordinates.
        """

    def GetWindowHandle(self, /) -> int:
        """
        Retrieve the platform window handle for this Window.
        """

    def SendKeyPress(self, key_code: int, event_flags: int, /) -> None:
        """
        Simulate a key press. |key_code| is the VKEY_* value from Chromium's
        ui/events/keycodes/keyboard_codes.h header (VK_* values on Windows).
        |event_flags| is some combination of EVENTFLAG_SHIFT_DOWN,
        EVENTFLAG_CONTROL_DOWN and/or EVENTFLAG_ALT_DOWN. This method is exposed
        primarily for testing purposes.
        """

    def SendMouseMove(self, screen_x: int, screen_y: int, /) -> None:
        """
        Simulate a mouse move. The mouse cursor will be moved to the specified
        (screen_x, screen_y) position. This method is exposed primarily for
        testing purposes.
        """

    def SetAccelerator(
        self,
        command_id: int,
        key_code: int,
        shift_pressed: bool,
        ctrl_pressed: bool,
        alt_pressed: bool,
        high_priority: bool,
        /,
    ) -> None:
        """
        Set the keyboard accelerator for the specified |command_id|. |key_code|
        can be any virtual key or character value. Required modifier keys are
        specified by |shift_pressed|, |ctrl_pressed| and/or |alt_pressed|.
        CefWindowDelegate::OnAccelerator will be called if the keyboard
        combination is triggered while this window has focus.

        The |high_priority| value will be considered if a child CefBrowserView has
        focus when the keyboard combination is triggered. If |high_priority| is
        true then the key event will not be forwarded to the web content
        (`keydown` event handler) or CefKeyboardHandler first. If |high_priority|
        is false then the behavior will depend on the
        CefBrowserView::SetPreferAccelerators configuration.
        """

    def RemoveAccelerator(self, command_id: int, /) -> None:
        """
        Remove the keyboard accelerator for the specified |command_id|.
        """

    def RemoveAllAccelerators(self, /) -> None:
        """
        Remove all keyboard accelerators.
        """

    def SetThemeColor(self, color_id: int, color: int, /) -> None:
        """
        Override a standard theme color or add a custom color associated with
        |color_id|. See cef_color_ids.h for standard ID values. Recommended usage
        is as follows:

        1. Customize the default native/OS theme by calling SetThemeColor before
           showing the first Window. When done setting colors call
           CefWindow::ThemeChanged to trigger CefViewDelegate::OnThemeChanged
           notifications.
        2. Customize the current native/OS or Chrome theme after it changes by
           calling SetThemeColor from the CefWindowDelegate::OnThemeColorsChanged
           callback. CefViewDelegate::OnThemeChanged notifications will then be
           triggered automatically.

        The configured color will be available immediately via
        CefView::GetThemeColor and will be applied to each View in this Window's
        component hierarchy when CefViewDelegate::OnThemeChanged is called. See
        OnThemeColorsChanged documentation for additional details.

        Clients wishing to add custom colors should use |color_id| values >=
        CEF_ChromeColorsEnd.
        """

    def ThemeChanged(self, /) -> None:
        """
        Trigger CefViewDelegate::OnThemeChanged callbacks for each View in this
        Window's component hierarchy. Unlike a native/OS or Chrome theme change
        this method does not reset theme colors to standard values and does not
        result in a call to CefWindowDelegate::OnThemeColorsChanged.

        Do not call this method from CefWindowDelegate::OnThemeColorsChanged or
        CefViewDelegate::OnThemeChanged.
        """

    def GetRuntimeStyle(self, /) -> cef_runtime_style_t:
        """
        Returns the runtime style for this Window (ALLOY or CHROME). See
        cef_runtime_style_t documentation for details.
        """
