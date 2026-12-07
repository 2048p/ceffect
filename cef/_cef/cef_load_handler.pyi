# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_frame import CefFrame
from .internal.cef_types import cef_errorcode_t, cef_transition_type_t

class CefLoadHandler:
    """
    Implement this interface to handle events related to browser load status.
    The methods of this class will be called on the browser process UI thread or
    render process main thread (TID_RENDERER).
    """

    ErrorCode: TypeAlias = cef_errorcode_t
    TransitionType: TypeAlias = cef_transition_type_t

    def __init__(self, /) -> None: ...
    def OnLoadingStateChange(
        self, browser: CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool, /
    ) -> None:
        """
        Called when the loading state has changed. This callback will be executed
        twice -- once when loading is initiated either programmatically or by user
        action, and once when loading is terminated due to completion,
        cancellation of failure. It will be called before any calls to OnLoadStart
        and after all calls to OnLoadError and/or OnLoadEnd.
        """

    def OnLoadStart(
        self, browser: CefBrowser, frame: CefFrame, transition_type: cef_transition_type_t, /
    ) -> None:
        """
        Called after a navigation has been committed and before the browser begins
        loading contents in the frame. The |frame| value will never be empty --
        call the IsMain() method to check if this frame is the main frame.
        |transition_type| provides information about the source of the navigation
        and an accurate value is only available in the browser process. Multiple
        frames may be loading at the same time. Sub-frames may start or continue
        loading after the main frame load has ended. This method will not be
        called for same page navigations (fragments, history state, etc.) or for
        navigations that fail or are canceled before commit. For notification of
        overall browser load status use OnLoadingStateChange instead.
        """

    def OnLoadEnd(self, browser: CefBrowser, frame: CefFrame, httpStatusCode: int, /) -> None:
        """
        Called when the browser is done loading a frame. The |frame| value will
        never be empty -- call the IsMain() method to check if this frame is the
        main frame. Multiple frames may be loading at the same time. Sub-frames
        may start or continue loading after the main frame load has ended. This
        method will not be called for same page navigations (fragments, history
        state, etc.) or for navigations that fail or are canceled before commit.
        For notification of overall browser load status use OnLoadingStateChange
        instead.
        """

    def OnLoadError(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        errorCode: cef_errorcode_t,
        errorText: str,
        failedUrl: str,
        /,
    ) -> None:
        """
        Called when a navigation fails or is canceled. This method may be called
        by itself if before commit or in combination with OnLoadStart/OnLoadEnd if
        after commit. |errorCode| is the error code number, |errorText| is the
        error text and |failedUrl| is the URL that failed to load.
        See net\\base\\net_error_list.h for complete descriptions of the error
        codes.
        """
