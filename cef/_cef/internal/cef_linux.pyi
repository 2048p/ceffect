# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import overload

from ..internal.cef_types_runtime import cef_runtime_style_t
from ..internal.cef_types_wrappers import CefRect

class CefMainArgs:
    """
    Class representing CefExecuteProcess arguments.
    """

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, argc: int, argv: list[str], /) -> None: ...
    @property
    def argc(self, /) -> int: ...
    @property
    def argv(self, /) -> list[str]: ...

class CefWindowInfo:
    """
    Class representing window information.
    """

    def __init__(self, /) -> None: ...

    window_name: str
    """
    The initial title of the window, to be set when the window is created.
    Some layout managers (e.g., Compiz) can look at the window title
    in order to decide where to place the window when it is
    created. When this attribute is not empty, the window title will
    be set before the window is mapped to the dispay. Otherwise the
    title will be initially empty.
    """

    bounds: CefRect
    """
    Initial window bounds.
    """

    parent_window: int
    """
    Pointer for the parent window.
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
    Pointer for the new browser window. Only used with windowed rendering.
    """

    runtime_style: cef_runtime_style_t
    """
    Optionally change the runtime style. Alloy style will always be used if
    |windowless_rendering_enabled| is true. See cef_runtime_style_t
    documentation for details.
    """

    def SetAsChild(self, parent: int | None, bounds: CefRect, /) -> None:
        """
        Create the browser as a child window.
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
