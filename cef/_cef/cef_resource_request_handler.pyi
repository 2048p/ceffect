# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_callback import CefCallback
from .cef_frame import CefFrame
from .cef_request import CefRequest
from .cef_resource_handler import CefResourceHandler
from .cef_response import CefResponse
from .cef_response_filter import CefResponseFilter
from .internal.cef_string_wrappers import CefString
from .internal.cef_types import CefCookie, cef_return_value_t, cef_urlrequest_status_t

class CefResourceRequestHandler:
    """
    Implement this interface to handle events related to browser requests. The
    methods of this class will be called on the IO thread unless otherwise
    indicated.
    """

    ReturnValue: TypeAlias = cef_return_value_t
    URLRequestStatus: TypeAlias = cef_urlrequest_status_t

    def __init__(self, /) -> None: ...
    def GetCookieAccessFilter(
        self, browser: CefBrowser | None, frame: CefFrame | None, request: CefRequest, /
    ) -> CefCookieAccessFilter | None:
        """
        Called on the IO thread before a resource request is loaded. The |browser|
        and |frame| values represent the source of the request, and may be NULL
        for requests originating from service workers or CefURLRequest. To
        optionally filter cookies for the request return a CefCookieAccessFilter
        object. The |request| object cannot not be modified in this callback.
        """

    def OnBeforeResourceLoad(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        callback: CefCallback,
        /,
    ) -> cef_return_value_t:
        """
        Called on the IO thread before a resource request is loaded. The |browser|
        and |frame| values represent the source of the request, and may be NULL
        for requests originating from service workers or CefURLRequest. To
        redirect or change the resource load optionally modify |request|.
        Modification of the request URL will be treated as a redirect. Return
        RV_CONTINUE to continue the request immediately. Return RV_CONTINUE_ASYNC
        and call CefCallback methods at a later time to continue or cancel the
        request asynchronously. Return RV_CANCEL to cancel the request
        immediately.
        """

    def GetResourceHandler(
        self, browser: CefBrowser | None, frame: CefFrame | None, request: CefRequest, /
    ) -> CefResourceHandler | None:
        """
        Called on the IO thread before a resource is loaded. The |browser| and
        |frame| values represent the source of the request, and may be NULL for
        requests originating from service workers or CefURLRequest. To allow the
        resource to load using the default network loader return NULL. To specify
        a handler for the resource return a CefResourceHandler object. The
        |request| object cannot not be modified in this callback.
        """

    def OnResourceRedirect(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        response: CefResponse,
        new_url: CefString,
        /,
    ) -> None:
        """
        Called on the IO thread when a resource load is redirected. The |browser|
        and |frame| values represent the source of the request, and may be NULL
        for requests originating from service workers or CefURLRequest. The
        |request| parameter will contain the old URL and other request-related
        information. The |response| parameter will contain the response that
        resulted in the redirect. The |new_url| parameter will contain the new URL
        and can be changed if desired. The |request| and |response| objects cannot
        be modified in this callback.
        """

    def OnResourceResponse(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        response: CefResponse,
        /,
    ) -> bool:
        """
        Called on the IO thread when a resource response is received. The
        |browser| and |frame| values represent the source of the request, and may
        be NULL for requests originating from service workers or CefURLRequest. To
        allow the resource load to proceed without modification return false. To
        redirect or retry the resource load optionally modify |request| and return
        true. Modification of the request URL will be treated as a redirect.
        Requests handled using the default network loader cannot be redirected in
        this callback. The |response| object cannot be modified in this callback.

        WARNING: Redirecting using this method is deprecated. Use
        OnBeforeResourceLoad or GetResourceHandler to perform redirects.
        """

    def GetResourceResponseFilter(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        response: CefResponse,
        /,
    ) -> CefResponseFilter | None:
        """
        Called on the IO thread to optionally filter resource response content.
        The |browser| and |frame| values represent the source of the request, and
        may be NULL for requests originating from service workers or
        CefURLRequest. |request| and |response| represent the request and response
        respectively and cannot be modified in this callback.
        """

    def OnResourceLoadComplete(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        response: CefResponse,
        status: cef_urlrequest_status_t,
        received_content_length: int,
        /,
    ) -> None:
        """
        Called on the IO thread when a resource load has completed. The |browser|
        and |frame| values represent the source of the request, and may be NULL
        for requests originating from service workers or CefURLRequest. |request|
        and |response| represent the request and response respectively and cannot
        be modified in this callback. |status| indicates the load completion
        status. |received_content_length| is the number of response bytes actually
        read. This method will be called for all requests, including requests that
        are aborted due to CEF shutdown or destruction of the associated browser.
        In cases where the associated browser is destroyed this callback may
        arrive after the CefLifeSpanHandler::OnBeforeClose callback for that
        browser. The CefFrame::IsValid method can be used to test for this
        situation, and care should be taken not to call |browser| or |frame|
        methods that modify state (like LoadURL, SendProcessMessage, etc.) if the
        frame is invalid.
        """

    def OnProtocolExecution(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        allow_os_execution: ctypes.c_bool,
        /,
    ) -> None:
        """
        Called on the IO thread to handle requests for URLs with an unknown
        protocol component. The |browser| and |frame| values represent the source
        of the request, and may be NULL for requests originating from service
        workers or CefURLRequest. |request| cannot be modified in this callback.
        Set |allow_os_execution| to true to attempt execution via the registered
        OS protocol handler, if any. SECURITY WARNING: YOU SHOULD USE THIS METHOD
        TO ENFORCE RESTRICTIONS BASED ON SCHEME, HOST OR OTHER URL ANALYSIS BEFORE
        ALLOWING OS EXECUTION.
        """

class CefCookieAccessFilter:
    """
    Implement this interface to filter cookies that may be sent or received from
    resource requests. The methods of this class will be called on the IO thread
    unless otherwise indicated.
    """

    def __init__(self, /) -> None: ...
    def CanSendCookie(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        cookie: CefCookie,
        /,
    ) -> bool:
        """
        Called on the IO thread before a resource request is sent. The |browser|
        and |frame| values represent the source of the request, and may be NULL
        for requests originating from service workers or CefURLRequest. |request|
        cannot be modified in this callback. Return true if the specified cookie
        can be sent with the request or false otherwise.
        """

    def CanSaveCookie(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
        request: CefRequest,
        response: CefResponse,
        cookie: CefCookie,
        /,
    ) -> bool:
        """
        Called on the IO thread after a resource response is received. The
        |browser| and |frame| values represent the source of the request, and may
        be NULL for requests originating from service workers or CefURLRequest.
        |request| cannot be modified in this callback. Return true if the
        specified cookie returned with the response can be saved or false
        otherwise.
        """
