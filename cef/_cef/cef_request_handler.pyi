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
from .internal.cef_types import (
    cef_errorcode_t,
    cef_termination_status_t,
    cef_window_open_disposition_t,
)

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
        self,
        browser: CefBrowser,
        frame: CefFrame,
        request: CefRequest,
        user_gesture: bool,
        is_redirect: bool,
        /,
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

    def GetResourceRequestHandler(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        request: CefRequest,
        is_navigation: bool,
        is_download: bool,
        request_initiator: str,
        disable_default_handling: ctypes.c_bool,
        /,
    ) -> CefResourceRequestHandler | None:
        """
        Called on the browser process IO thread before a resource request is
        initiated. The |browser| and |frame| values represent the source of the
        request. |request| represents the request contents and cannot be modified
        in this callback. |is_navigation| will be true if the resource request is
        a navigation. |is_download| will be true if the resource request is a
        download. |request_initiator| is the origin (scheme + domain) of the page
        that initiated the request. Set |disable_default_handling| to true to
        disable default handling of the request, in which case it will need to be
        handled via CefResourceRequestHandler::GetResourceHandler or it will be
        canceled. To allow the resource load to proceed with default handling
        return NULL. To specify a handler for the resource return a
        CefResourceRequestHandler object. If this callback returns NULL the same
        method will be called on the associated CefRequestContextHandler, if any.
        """

    def GetAuthCredentials(
        self,
        browser: CefBrowser,
        origin_url: str,
        isProxy: bool,
        host: str,
        port: int,
        realm: str,
        scheme: str,
        callback: CefAuthCallback,
        /,
    ) -> bool:
        """
        Called on the IO thread when the browser needs credentials from the user.
        |origin_url| is the origin making this authentication request. |isProxy|
        indicates whether the host is a proxy server. |host| contains the hostname
        and |port| contains the port number. |realm| is the realm of the challenge
        and may be empty. |scheme| is the authentication scheme used, such as
        "basic" or "digest", and will be empty if the source of the request is an
        FTP server. Return true to continue the request and call
        CefAuthCallback::Continue() either in this method or at a later time when
        the authentication information is available. Return false to cancel the
        request immediately.
        """

    def OnCertificateError(
        self,
        browser: CefBrowser,
        cert_error: cef_errorcode_t,
        request_url: str,
        ssl_info: CefSSLInfo,
        callback: CefCallback,
        /,
    ) -> bool:
        """
        Called on the UI thread to handle requests for URLs with an invalid
        SSL certificate. Return true and call CefCallback methods either in this
        method or at a later time to continue or cancel the request. Return false
        to cancel the request immediately. If
        cef_settings_t.ignore_certificate_errors is set all invalid certificates
        will be accepted without calling this method.
        """

    def OnSelectClientCertificate(
        self,
        browser: CefBrowser,
        isProxy: bool,
        host: str,
        port: int,
        certificates: list[CefX509Certificate],
        callback: CefSelectClientCertificateCallback,
        /,
    ) -> bool:
        """
        Called on the UI thread when a client certificate is being requested for
        authentication. Return false to use the default behavior.  If the
        |certificates| list is not empty the default behavior will be to display a
        dialog for certificate selection. If the |certificates| list is empty then
        the default behavior will be not to show a dialog and it will continue
        without using any certificate. Return true and call
        CefSelectClientCertificateCallback::Select either in this method or at a
        later time to select a certificate. Do not call Select or call it with
        NULL to continue without using any certificate. |isProxy| indicates
        whether the host is an HTTPS proxy or the origin server. |host| and |port|
        contains the hostname and port of the SSL server. |certificates| is the
        list of certificates to choose from; this list has already been pruned by
        Chromium so that it only contains certificates from issuers that the
        server trusts.
        """

    def OnRenderViewReady(self, browser: CefBrowser, /) -> None:
        """
        Called on the browser process UI thread when the render view associated
        with |browser| is ready to receive/handle IPC messages in the render
        process.
        """

    def OnRenderProcessUnresponsive(
        self, browser: CefBrowser, callback: CefUnresponsiveProcessCallback, /
    ) -> bool:
        """
        Called on the browser process UI thread when the render process is
        unresponsive as indicated by a lack of input event processing for at
        least 15 seconds. Return false for the default behavior which is to
        continue waiting with Alloy style or display of the "Page
        unresponsive" dialog with Chrome style. Return true and don't
        execute the callback to continue waiting without display of the Chrome
        style dialog. Return true and call CefUnresponsiveProcessCallback::Wait
        either in this method or at a later time to reset the wait timer.
        In cases where you continue waiting there may be another call to this
        method if the process remains unresponsive. Return true and call
        CefUnresponsiveProcessCallback::Terminate either in this method or at a
        later time to terminate the unresponsive process, resulting in a call to
        OnRenderProcessTerminated. OnRenderProcessResponsive will be called if the
        process becomes responsive after this method is called. This functionality
        depends on the hang monitor which can be disabled by passing the
        `--disable-hang-monitor` command-line flag.
        """

    def OnRenderProcessResponsive(self, browser: CefBrowser, /) -> None:
        """
        Called on the browser process UI thread when the render process becomes
        responsive after previously being unresponsive. See documentation on
        OnRenderProcessUnresponsive.
        """

    def OnRenderProcessTerminated(
        self,
        browser: CefBrowser,
        status: cef_termination_status_t,
        error_code: int,
        error_string: str,
        /,
    ) -> None:
        """
        Called on the browser process UI thread when the render process
        terminates unexpectedly. |status| indicates how the process terminated.
        |error_code| and |error_string| represent the error that would be
        displayed in Chrome's "Aw, Snap!" view. Possible |error_code| values
        include cef_resultcode_t non-normal exit values and platform-specific
        crash values (for example, a Posix signal or Windows hardware exception).
        """

    def OnDocumentAvailableInMainFrame(self, browser: CefBrowser, /) -> None:
        """
        Called on the browser process UI thread when the window.document object of
        the main frame has been created.
        """
