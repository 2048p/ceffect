# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

from .cef_browser import CefBrowser
from .cef_frame import CefFrame
from .cef_request import CefRequest
from .cef_request_context import CefRequestContext
from .cef_resource_request_handler import CefResourceRequestHandler

class CefRequestContextHandler:
    """
    Implement this interface to provide handler implementations. The handler
    instance will not be released until all objects related to the context have
    been destroyed.
    """

    def __init__(self, /) -> None: ...
    def OnRequestContextInitialized(self, request_context: CefRequestContext, /) -> None:
        """
        Called on the browser process UI thread immediately after the request
        context has been initialized.
        """

    def GetResourceRequestHandler(
        self,
        browser: CefBrowser | None,
        frame: CefFrame | None,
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
        request, and may be NULL for requests originating from service workers or
        CefURLRequest. |request| represents the request contents and cannot be
        modified in this callback. |is_navigation| will be true if the resource
        request is a navigation. |is_download| will be true if the resource
        request is a download. |request_initiator| is the origin (scheme + domain)
        of the page that initiated the request. Set |disable_default_handling| to
        true to disable default handling of the request, in which case it will
        need to be handled via CefResourceRequestHandler::GetResourceHandler or it
        will be canceled. To allow the resource load to proceed with default
        handling return NULL. To specify a handler for the resource return a
        CefResourceRequestHandler object. This method will not be called if the
        client associated with |browser| returns a non-NULL value from
        CefRequestHandler::GetResourceRequestHandler for the same request
        (identified by CefRequest::GetIdentifier).
        """
