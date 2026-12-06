# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TypeAlias
from .cef_auth_callback import CefAuthCallback
from .cef_browser import CefBrowser
from .cef_callback import CefCallback
from .cef_frame import CefFrame
from .cef_request import CefRequest
from .cef_resource_request_handler import CefResourceRequestHandler
from .cef_ssl_info import CefSSLInfo
from .cef_unresponsive_process_callback import CefUnresponsiveProcessCallback
from .cef_x509_certificate import CefX509Certificate
from .internal.cef_types import cef_errorcode_t, cef_termination_status_t, cef_window_open_disposition_t

class CefSelectClientCertificateCallback:
    """
    Callback interface used to select a client certificate for authentication.
    """

    def Select(self, cert: CefX509Certificate | None, /) -> None:
        """
        Chooses the specified certificate for client certificate authentication.
        NULL value means that no client certificate should be used.
        """

class CefRequestHandler:
    """
    Implement this interface to handle events related to browser requests. The
    methods of this class will be called on the thread indicated.
    """

    TerminationStatus: TypeAlias = cef_termination_status_t
    WindowOpenDisposition: TypeAlias = cef_window_open_disposition_t
    X509CertificateList: TypeAlias = list[CefX509Certificate]

    def __init__(self, /) -> None: ...
    def OnBeforeBrowse(
        self, browser: CefBrowser, frame: CefFrame, request: CefRequest, user_gesture: bool, is_redirect: bool, /
    ) -> bool:
        """
        Called on the UI thread before browser navigation. Return true to cancel
        the navigation or false to allow the navigation to proceed. The |request|
        object cannot be modified in this callback.
        CefLoadHandler::OnLoadingStateChange will be called twice in all cases.
        If the navigation is allowed CefLoadHandler::OnLoadStart and
        CefLoadHandler::OnLoadEnd will be called. If the navigation is canceled
        CefLoadHandler::OnLoadError will be called with an |errorCode| value of
        ERR_ABORTED. The |user_gesture| value will be true if the browser
        navigated via explicit user gesture (e.g. clicking a link) or false if it
        navigated automatically (e.g. via the DomContentLoaded event).
        """

    def OnOpenURLFromTab(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        target_url: str,
        target_disposition: cef_window_open_disposition_t,
        user_gesture: bool,
        /,
    ) -> bool:
        """
        Called on the UI thread before OnBeforeBrowse in certain limited cases
        where navigating a new or different browser might be desirable. This
        includes user-initiated navigation that might open in a special way (e.g.
        links clicked via middle-click or ctrl + left-click) and certain types of
        cross-origin navigation initiated from the renderer process (e.g.
        navigating the top-level frame to/from a file URL). The |browser| and
        |frame| values represent the source of the navigation. The
        |target_disposition| value indicates where the user intended to navigate
        the browser based on standard Chromium behaviors (e.g. current tab,
        new tab, etc). The |user_gesture| value will be true if the browser
        navigated via explicit user gesture (e.g. clicking a link) or false if it
        navigated automatically (e.g. via the DomContentLoaded event). Return true
        to cancel the navigation or false to allow the navigation to proceed in
        the source browser's top-level frame.
        """

