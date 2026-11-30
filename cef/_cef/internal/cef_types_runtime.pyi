# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import enum
from typing import Final

class cef_runtime_style_t(enum.IntEnum):
    """
    CEF supports both a Chrome runtime style (based on the Chrome UI layer) and
    an Alloy runtime style (based on the Chromium content layer). Chrome style
    provides the full Chrome UI and browser functionality whereas Alloy style
    provides less default browser functionality but adds additional client
    callbacks and support for windowless (off-screen) rendering. The style type
    is individually configured for each window/browser at creation time and
    different styles can be mixed during runtime. For additional comparative
    details on runtime styles see
    https://chromiumembedded.github.io/cef/architecture#cef3

    Windowless rendering will always use Alloy style. Windowed rendering with a
    default window or client-provided parent window can configure the style via
    CefWindowInfo.runtime_style. Windowed rendering with the Views framework can
    configure the style via CefWindowDelegate::GetWindowRuntimeStyle and
    CefBrowserViewDelegate::GetBrowserRuntimeStyle. Alloy style Windows with the
    Views framework can host only Alloy style BrowserViews but Chrome style
    Windows can host both style BrowserViews. Additionally, a Chrome style
    Window can host at most one Chrome style BrowserView but potentially
    multiple Alloy style BrowserViews. See CefWindowInfo.runtime_style
    documentation for any additional platform-specific limitations.
    """

    CEF_RUNTIME_STYLE_DEFAULT = 0
    """
    Use the default style. See above documentation for exceptions.
    """

    CEF_RUNTIME_STYLE_CHROME = 1
    """
    Use Chrome style.
    """

    CEF_RUNTIME_STYLE_ALLOY = 2
    """
    Use Alloy style.
    """

CEF_RUNTIME_STYLE_DEFAULT: Final = cef_runtime_style_t.CEF_RUNTIME_STYLE_DEFAULT
CEF_RUNTIME_STYLE_CHROME: Final = cef_runtime_style_t.CEF_RUNTIME_STYLE_CHROME
CEF_RUNTIME_STYLE_ALLOY: Final = cef_runtime_style_t.CEF_RUNTIME_STYLE_ALLOY
