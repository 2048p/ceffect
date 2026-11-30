# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types_runtime import cef_runtime_style_t
from ..internal.cef_types_wrappers import CefRect

class CefMainArgs:
    """
    Class representing CefExecuteProcess arguments.
    """

    instance: int

    def __init__(self, hInstance: int = 0, /) -> None: ...

class CefWindowInfo:
    """
    Class representing window information.
    """

    def __init__(self, /) -> None: ...

    ex_style: int
    """
    Standard parameters required by CreateWindowEx()
    """

    window_name: str
    """
    Standard parameters required by CreateWindowEx()
    """

    style: int
    """
    Standard parameters required by CreateWindowEx()
    """

    bounds: CefRect
    """
    Standard parameters required by CreateWindowEx()
    """

    parent_window: int
    """
    Standard parameters required by CreateWindowEx()
    """

    menu: int
    """
    Standard parameters required by CreateWindowEx()
    """

    windowless_rendering_enabled: int
    """
    Set to true (1) to create the browser using windowless (off-screen)
    rendering. No window will be created for the browser and all rendering
    will occur via the CefRenderHandler interface. The |parent_window| value
    will be used to identify monitor info and to act as the parent window for
    dialogs, context menus, etc. If |parent_window| is not provided then the
    main screen monitor will be used and some functionality that requires a
    parent window may not function correctly. In order to create windowless
    browsers the CefSettings.windowless_rendering_enabled value must be set to
    true. Transparent painting is enabled by default but can be disabled by
    setting CefBrowserSettings.background_color to an opaque value.
    """

    shared_texture_enabled: int
    """
    Set to true (1) to enable shared textures for windowless rendering. Only
    valid if windowless_rendering_enabled above is also set to true. Currently
    only supported on Windows (D3D11).
    """

    external_begin_frame_enabled: int
    """
    Set to true (1) to enable the ability to issue BeginFrame requests from
    the client application by calling CefBrowserHost::SendExternalBeginFrame.
    """

    window: int
    """
    Handle for the new browser window. Only used with windowed rendering.
    """

    runtime_style: cef_runtime_style_t
    """
    Optionally change the runtime style. Alloy style will always be used if
    |windowless_rendering_enabled| is true. See cef_runtime_style_t
    documentation for details.
    """

    def SetAsChild(self, parent: int | None, windowBounds: CefRect, /) -> None:
        """
        Create the browser as a child window.
        """

    def SetAsPopup(self, parent: int | None, windowName: str, /) -> None:
        """
        Create the browser as a popup window.
        """

    def SetAsWindowless(self, parent: int | None, /) -> None:
        """
        Create the browser using windowless (off-screen) rendering. No window
        will be created for the browser and all rendering will occur via the
        CefRenderHandler interface. The |parent| value will be used to identify
        monitor info and to act as the parent window for dialogs, context menus,
        etc. If |parent| is not provided then the main screen monitor will be used
        and some functionality that requires a parent window may not function
        correctly. In order to create windowless browsers the
        CefSettings.windowless_rendering_enabled value must be set to true.
        Transparent painting is enabled by default but can be disabled by setting
        CefBrowserSettings.background_color to an opaque value.
        """

def CefSetOSModalLoop(osModalLoop: bool, /) -> None:
    """
    Set to true before calling Windows APIs like TrackPopupMenu that enter a
    modal message loop. Set to false after exiting the modal message loop.
    Use the CefSetNestableTasksAllowed function instead in cases where the
    browser content may be resized during native message loop execution (see
    that function for usage restrictions).
    """
