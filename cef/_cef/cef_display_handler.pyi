# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .cef_frame import CefFrame
from .internal.cef_string_wrappers import CefString
from .internal.cef_types import CefCursorInfo, cef_cursor_type_t, cef_log_severity_t
from .internal.cef_types_wrappers import CefRect, CefSize

class CefDisplayHandler:
    """
    Implement this interface to handle events related to browser display state.
    The methods of this class will be called on the UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnAddressChange(self, browser: CefBrowser, frame: CefFrame, url: str, /) -> None:
        """
        Called when a frame's address has changed.
        """

    def OnTitleChange(self, browser: CefBrowser, title: str, /) -> None:
        """
        Called when the page title changes.
        """

    def OnFaviconURLChange(self, browser: CefBrowser, icon_urls: list[str], /) -> None:
        """
        Called when the page icon changes.
        """

    def OnFullscreenModeChange(self, browser: CefBrowser, fullscreen: bool, /) -> None:
        """
        Called when web content in the page has toggled fullscreen mode. If
        |fullscreen| is true the content will automatically be sized to fill the
        browser content area. If |fullscreen| is false the content will
        automatically return to its original size and position. With Alloy style
        the client is responsible for triggering the fullscreen transition (for
        example, by calling CefWindow::SetFullscreen when using Views). With
        Chrome style the fullscreen transition will be triggered automatically.
        The CefWindowDelegate::OnWindowFullscreenTransition method will be called
        during the fullscreen transition for notification purposes.
        """

    def OnTooltip(self, browser: CefBrowser, text: CefString, /) -> bool:
        """
        Called when the browser is about to display a tooltip. |text| contains the
        text that will be displayed in the tooltip. To handle the display of the
        tooltip yourself return true. Otherwise, you can optionally modify |text|
        and then return false to allow the browser to display the tooltip.
        When window rendering is disabled the application is responsible for
        drawing tooltips and the return value is ignored.
        """

    def OnStatusMessage(self, browser: CefBrowser, value: str, /) -> None:
        """
        Called when the browser receives a status message. |value| contains the
        text that will be displayed in the status message.
        """

    def OnConsoleMessage(
        self,
        browser: CefBrowser,
        level: cef_log_severity_t,
        message: str,
        source: str,
        line: int,
        /,
    ) -> bool:
        """
        Called to display a console message. Return true to stop the message from
        being output to the console.
        """

    def OnAutoResize(self, browser: CefBrowser, new_size: CefSize, /) -> bool:
        """
        Called when auto-resize is enabled via
        CefBrowserHost::SetAutoResizeEnabled and the contents have auto-resized.
        |new_size| will be the desired size in DIP coordinates. Return true if
        the resize was handled or false for default handling.
        """

    def OnLoadingProgressChange(self, browser: CefBrowser, progress: float, /) -> None:
        """
        Called when the overall page loading progress has changed. |progress|
        ranges from 0.0 to 1.0.
        """

    def OnMediaAccessChange(
        self, browser: CefBrowser, has_video_access: bool, has_audio_access: bool, /
    ) -> None:
        """
        Called when the browser's access to an audio and/or video source has
        changed.
        """

    def OnContentsBoundsChange(self, browser: CefBrowser, new_bounds: CefRect, /) -> bool:
        """
        Called when JavaScript is requesting new bounds via window.moveTo/By() or
        window.resizeTo/By(). |new_bounds| are in DIP screen coordinates.

        With Views-hosted browsers |new_bounds| are the desired bounds for
        the containing CefWindow and may be passed directly to
        CefWindow::SetBounds. With external (client-provided) parent on macOS and
        Windows |new_bounds| are the desired frame bounds for the containing root
        window. With other non-Views browsers |new_bounds| are the desired bounds
        for the browser content only unless the client implements either
        CefDisplayHandler::GetRootWindowScreenRect for windowed browsers or
        CefRenderHandler::GetWindowScreenRect for windowless browsers. Clients may
        expand browser content bounds to window bounds using OS-specific or
        CefDisplay methods.

        Return true if this method was handled or false for default handling.
        Default move/resize behavior is only provided with Views-hosted Chrome
        style browsers.
        """

    def GetRootWindowScreenRect(self, browser: CefBrowser, rect: CefRect, /) -> bool:
        """
        Called to retrieve the external (client-provided) root window rectangle in
        screen DIP coordinates. Only called for windowed browsers on Windows and
        Linux. Return true if the rectangle was provided. Return false to use the
        root window bounds on Windows or the browser content bounds on Linux. For
        additional usage details see CefBrowserHost::NotifyScreenInfoChanged.
        """

    def OnCursorChange(
        self,
        browser: CefBrowser,
        cursor: int | None,
        type: cef_cursor_type_t,
        custom_cursor_info: CefCursorInfo,
        /,
    ) -> bool:
        """
        Called when the browser's cursor has changed. If |type| is CT_CUSTOM then
        |custom_cursor_info| will be populated with the custom cursor information.
        Return true if the cursor change was handled or false for default
        handling.
        """
