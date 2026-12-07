# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from collections.abc import Callable
from typing import TypeAlias

from ..cef_browser import CefBrowser
from ..cef_callback import CefCallback
from ..cef_frame import CefFrame
from ..cef_request import CefRequest
from ..cef_resource_handler import CefResourceHandler
from ..internal.cef_types import cef_return_value_t

class CefResourceManager:
    """
    Class for managing multiple resource providers. For each resource request
    providers will be called in order and have the option to (a) handle the
    request by returning a CefResourceHandler, (b) pass the request to the next
    provider in order, or (c) stop handling the request. See comments on the
    Request object for additional usage information. The methods of this class
    may be called on any browser process thread unless otherwise indicated.
    """

    UrlFilter: TypeAlias = Callable[[str], str]
    MimeTypeResolver: TypeAlias = Callable[[str], str]

    class Request:
        """
        Object representing a request. Each request object is used for a single
        call to Provider::OnRequest and will become detached (meaning the
        callbacks will no longer trigger) after Request::Continue or Request::Stop
        is called. A request passed to Provider::OnRequestCanceled will already
        have been detached. The methods of this class may be called on any browser
        process thread.
        """

        def url(self, /) -> str:
            """
            Returns the URL associated with this request. The returned value will be
            fully qualified but will not contain query or fragment components. It
            will already have been passed through the URL filter.
            """

        def browser(self, /) -> CefBrowser | None:
            """
            Returns the CefBrowser associated with this request.
            """

        def frame(self, /) -> CefFrame | None:
            """
            Returns the CefFrame associated with this request.
            """

        def request(self, /) -> CefRequest:
            """
            Returns the CefRequest associated with this request.
            """

        def url_filter(self, /) -> Callable[[str], str]:
            """
            Returns the current URL filter.
            """

        def mime_type_resolver(self, /) -> Callable[[str], str]:
            """
            Returns the current mime type resolver.
            """

        def Continue(self, handler: CefResourceHandler | None, /) -> None:
            """
            Continue handling the request. If |handler| is non-NULL then no
            additional providers will be called and the |handler| value will be
            returned via CefResourceManager::GetResourceHandler. If |handler| is
            NULL then the next provider in order, if any, will be called. If there
            are no additional providers then NULL will be returned via
            CefResourceManager:: GetResourceHandler.
            """

        def Stop(self, /) -> None:
            """
            Stop handling the request. No additional providers will be called and
            NULL will be returned via CefResourceManager::GetResourceHandler.
            """

    class Provider:
        """
        Interface implemented by resource providers. A provider may be created on
        any thread but the methods will be called on, and the object will be
        destroyed on, the browser process IO thread.
        """

        def __init__(self, /) -> None: ...
        def OnRequest(self, request: CefResourceManager.Request, /) -> bool:
            """
            Called to handle a request. If the provider knows immediately that it
            will not handle the request return false. Otherwise, return true and
            call Request::Continue or Request::Stop either in this method or
            asynchronously to indicate completion. See comments on Request for
            additional usage information.
            """

        def OnRequestCanceled(self, request: CefResourceManager.Request, /) -> None:
            """
            Called when a request has been canceled. It is still safe to dereference
            |request| but any calls to Request::Continue or Request::Stop will be
            ignored.
            """

    def __init__(self, /) -> None: ...
    def AddContentProvider(
        self, url: str, content: str, mime_type: str, order: int, identifier: str, /
    ) -> None:
        """
        Add a provider that maps requests for |url| to |content|. |url| should be
        fully qualified but not include a query or fragment component. If
        |mime_type| is empty the MimeTypeResolver will be used. See comments on
        AddProvider for usage of the |order| and |identifier| parameters.
        """

    def AddDirectoryProvider(
        self, url_path: str, directory_path: str, order: int, identifier: str, /
    ) -> None:
        """
        Add a provider that maps requests that start with |url_path| to files
        under |directory_path|. |url_path| should include an origin and optional
        path component only. Files will be loaded when a matching URL is
        requested. See comments on AddProvider for usage of the |order| and
        |identifier| parameters.
        """

    def AddArchiveProvider(
        self, url_path: str, archive_path: str, password: str, order: int, identifier: str, /
    ) -> None:
        """
        Add a provider that maps requests that start with |url_path| to files
        stored in the archive file at |archive_path|. |url_path| should include an
        origin and optional path component only. The archive file will be loaded
        when a matching URL is requested for the first time. See comments on
        AddProvider for usage of the |order| and |identifier| parameters.
        """

    def AddProvider(
        self, provider: CefResourceManager.Provider, order: int, identifier: str, /
    ) -> None:
        """
        Add a provider. This object takes ownership of |provider|. Providers will
        be called in ascending order based on the |order| value. Multiple
        providers sharing the same |order| value will be called in the order that
        they were added. The |identifier| value, which does not need to be unique,
        can be used to remove the provider at a later time.
        """

    def RemoveProviders(self, identifier: str, /) -> None:
        """
        Remove all providers with the specified |identifier| value. If any removed
        providers have pending requests the Provider::OnRequestCancel method will
        be called. The removed providers may be deleted immediately or at a later
        time.
        """

    def RemoveAllProviders(self, /) -> None:
        """
        Remove all providers. If any removed providers have pending requests the
        Provider::OnRequestCancel method will be called. The removed providers may
        be deleted immediately or at a later time.
        """

    def SetUrlFilter(self, filter: Callable[[str], str] | None, /) -> None:
        """
        Set the url filter. If not set the default no-op filter will be used.
        Changes to this value will not affect currently pending requests.
        """

    def SetMimeTypeResolver(self, resolver: Callable[[str], str] | None, /) -> None:
        """
        Set the mime type resolver. If not set the default resolver will be used.
        Changes to this value will not affect currently pending requests.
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
        Called from CefRequestHandler::OnBeforeResourceLoad on the browser process
        IO thread.
        """

    def GetResourceHandler(
        self, browser: CefBrowser | None, frame: CefFrame | None, request: CefRequest, /
    ) -> CefResourceHandler | None:
        """
        Called from CefRequestHandler::GetResourceHandler on the browser process
        IO thread.
        """
