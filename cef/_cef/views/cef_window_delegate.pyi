# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types import CefKeyEvent, cef_show_state_t, cef_state_t
from ..internal.cef_types_runtime import cef_runtime_style_t
from ..internal.cef_types_wrappers import CefRect
from ..views.cef_panel_delegate import CefPanelDelegate
from ..views.cef_window import CefWindow

class CefWindowDelegate(CefPanelDelegate):
    """
    Implement this interface to handle window events. The methods of this class
    will be called on the browser process UI thread unless otherwise indicated.
    """

    def __init__(self, /) -> None: ...
    def OnWindowCreated(self, window: CefWindow, /) -> None:
        """
        Called when |window| is created.
        """

    def OnWindowClosing(self, window: CefWindow, /) -> None:
        """
        Called when |window| is closing.
        """

    def OnWindowDestroyed(self, window: CefWindow, /) -> None:
        """
        Called when |window| is destroyed. Release all references to |window| and
        do not attempt to execute any methods on |window| after this callback
        returns.
        """

    def OnWindowActivationChanged(self, window: CefWindow, active: bool, /) -> None:
        """
        Called when |window| is activated or deactivated.
        """

    def OnWindowBoundsChanged(self, window: CefWindow, new_bounds: CefRect, /) -> None:
        """
        Called when |window| bounds have changed. |new_bounds| will be in DIP
        screen coordinates.
        """

    def OnWindowFullscreenTransition(self, window: CefWindow, is_completed: bool, /) -> None:
        """
        Called when |window| is transitioning to or from fullscreen mode. On MacOS
        the transition occurs asynchronously with |is_competed| set to false when
        the transition starts and true after the transition completes. On other
        platforms the transition occurs synchronously with |is_completed| set to
        true after the transition completes. With Alloy style you must also
        implement CefDisplayHandler::OnFullscreenModeChange to handle fullscreen
        transitions initiated by browser content.
        """

    def IsWindowModalDialog(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| should be created as a window modal dialog. Only
        called when a Window is returned via GetParentWindow() with |is_menu| set
        to false. All controls in the parent Window will be disabled while
        |window| is visible. This functionality is not supported by all Linux
        window managers. Alternately, use CefWindow::ShowAsBrowserModalDialog()
        for a browser modal dialog that works on all platforms.
        """

    def GetInitialBounds(self, window: CefWindow, /) -> CefRect:
        """
        Return the initial bounds for |window| in density independent pixel (DIP)
        coordinates. If this method returns an empty CefRect then
        GetPreferredSize() will be called to retrieve the size, and the window
        will be placed on the screen with origin (0,0). This method can be used in
        combination with CefView::GetBoundsInScreen() to restore the previous
        window bounds.
        """

    def GetInitialShowState(self, window: CefWindow, /) -> cef_show_state_t:
        """
        Return the initial show state for |window|.
        """

    def IsFrameless(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| should be created without a frame or title bar.
        The window will be resizable if CanResize() returns true. Use
        CefWindow::SetDraggableRegions() to specify draggable regions.
        """

    def WithStandardWindowButtons(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| should be created with standard window buttons
        like close, minimize and zoom. This method is only supported on macOS.
        """

    def AcceptsFirstMouse(self, window: CefWindow, /) -> cef_state_t:
        """
        Return whether the view should accept the initial mouse-down event,
        allowing it to respond to click-through behavior. If STATE_ENABLED is
        returned, the view will be sent a mouseDown: message for an initial
        mouse-down event, activating the view with one click, instead of clicking
        first to make the window active and then clicking the view.

        This method is only supported on macOS. For more details, refer to the
        documentation of acceptsFirstMouse.
        """

    def CanResize(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| can be resized.
        """

    def CanMaximize(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| can be maximized.
        """

    def CanMinimize(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| can be minimized.
        """

    def CanClose(self, window: CefWindow, /) -> bool:
        """
        Return true if |window| can be closed. This will be called for user-
        initiated window close actions and when CefWindow::Close() is called.
        """

    def OnAccelerator(self, window: CefWindow, command_id: int, /) -> bool:
        """
        Called when a keyboard accelerator registered with
        CefWindow::SetAccelerator is triggered. Return true if the accelerator was
        handled or false otherwise.
        """

    def OnKeyEvent(self, window: CefWindow, event: CefKeyEvent, /) -> bool:
        """
        Called after all other controls in the window have had a chance to
        handle the event. |event| contains information about the keyboard event.
        Return true if the keyboard event was handled or false otherwise.
        """

    def OnThemeColorsChanged(self, window: CefWindow, chrome_theme: bool, /) -> None:
        """
        Called after the native/OS or Chrome theme for |window| has changed.
        |chrome_theme| will be true if the notification is for a Chrome theme.

        Native/OS theme colors are configured globally and do not need to be
        customized for each Window individually. An example of a native/OS theme
        change that triggers this callback is when the user switches between dark
        and light mode during application lifespan. Native/OS theme changes can be
        disabled by passing the `--force-dark-mode` or `--force-light-mode`
        command-line flag.

        Chrome theme colors will be applied and this callback will be triggered
        if/when a BrowserView is added to the Window's component hierarchy. Chrome
        theme colors can be configured on a per-RequestContext basis using
        CefRequestContext::SetChromeColorScheme or (Chrome style only) by
        visiting chrome://settings/manageProfile. Any theme changes using those
        mechanisms will also trigger this callback. Chrome theme colors will be
        persisted and restored from disk cache.

        This callback is not triggered on Window creation so clients that wish to
        customize the initial native/OS theme must call CefWindow::SetThemeColor
        and CefWindow::ThemeChanged before showing the first Window.

        Theme colors will be reset to standard values before this callback is
        called for the first affected Window. Call CefWindow::SetThemeColor from
        inside this callback to override a standard color or add a custom color.
        CefViewDelegate::OnThemeChanged will be called after this callback for the
        complete |window| component hierarchy.
        """

    def GetWindowRuntimeStyle(self, /) -> cef_runtime_style_t:
        """
        Optionally change the runtime style for this Window. See
        cef_runtime_style_t documentation for details.
        """
