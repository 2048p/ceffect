# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_auth_callback import CefAuthCallback
from .cef_request import CefRequest
from .cef_request_context import CefRequestContext
from .cef_response import CefResponse
from .internal.cef_types import cef_errorcode_t, cef_urlrequest_status_t

class CefURLRequest:
    """
    Class used to make a URL request. URL requests are not associated with a
    browser instance so no CefClient callbacks will be executed. URL requests
    can be created on any valid CEF thread in either the browser or render
    process. Once created the methods of the URL request object must be accessed
    on the same thread that created it.
    """

    Status: TypeAlias = cef_urlrequest_status_t
    ErrorCode: TypeAlias = cef_errorcode_t
    @staticmethod
    def Create(
        request: CefRequest | None,
        client: CefURLRequestClient | None,
        request_context: CefRequestContext | None,
        /,
    ) -> CefURLRequest | None:
        """
        Create a new URL request that is not associated with a specific browser or
        frame. Use CefFrame::CreateURLRequest instead if you want the request to
        have this association, in which case it may be handled differently (see
        documentation on that method). A request created with this method may only
        originate from the browser process, and will behave as follows:
          - It may be intercepted by the client via CefResourceRequestHandler or
            CefSchemeHandlerFactory.
          - POST data may only contain only a single element of type PDE_TYPE_FILE
            or PDE_TYPE_BYTES.
          - If |request_context| is empty the global request context will be used.

        The |request| object will be marked as read-only after calling this
        method.
        """

    def GetRequest(self, /) -> CefRequest | None:
        """
        Returns the request object used to create this URL request. The returned
        object is read-only and should not be modified.
        """

    def GetClient(self, /) -> CefURLRequestClient | None:
        """
        Returns the client.
        """

    def GetRequestStatus(self, /) -> cef_urlrequest_status_t:
        """
        Returns the request status.
        """

    def GetRequestError(self, /) -> cef_errorcode_t:
        """
        Returns the request error if status is UR_CANCELED or UR_FAILED, or 0
        otherwise.
        """

    def GetResponse(self, /) -> CefResponse | None:
        """
        Returns the response, or NULL if no response information is available.
        Response information will only be available after the upload has
        completed. The returned object is read-only and should not be modified.
        """

    def ResponseWasCached(self, /) -> bool:
        """
        Returns true if the response body was served from the cache. This includes
        responses for which revalidation was required.
        """

    def Cancel(self, /) -> None:
        """
        Cancel the request.
        """

class CefURLRequestClient:
    """
    Interface that should be implemented by the CefURLRequest client. The
    methods of this class will be called on the same thread that created the
    request unless otherwise documented.
    """

    def __init__(self, /) -> None: ...
    def OnRequestComplete(self, request: CefURLRequest, /) -> None:
        """
        Notifies the client that the request has completed. Use the
        CefURLRequest::GetRequestStatus method to determine if the request was
        successful or not.
        """

    def OnUploadProgress(self, request: CefURLRequest, current: int, total: int, /) -> None:
        """
        Notifies the client of upload progress. |current| denotes the number of
        bytes sent so far and |total| is the total size of uploading data (or -1
        if chunked upload is enabled). This method will only be called if the
        UR_FLAG_REPORT_UPLOAD_PROGRESS flag is set on the request.
        """

    def OnDownloadProgress(self, request: CefURLRequest, current: int, total: int, /) -> None:
        """
        Notifies the client of download progress. |current| denotes the number of
        bytes received up to the call and |total| is the expected total size of
        the response (or -1 if not determined).
        """

    def OnDownloadData(self, request: CefURLRequest, data: memoryview, data_length: int, /) -> None:
        """
        Called when some part of the response is read. |data| contains the current
        bytes received since the last call. This method will not be called if the
        UR_FLAG_NO_DOWNLOAD_DATA flag is set on the request.
        """

    def GetAuthCredentials(
        self,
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
        |isProxy| indicates whether the host is a proxy server. |host| contains
        the hostname and |port| contains the port number. Return true to continue
        the request and call CefAuthCallback::Continue() when the authentication
        information is available. If the request has an associated browser/frame
        then returning false will result in a call to GetAuthCredentials on the
        CefRequestHandler associated with that browser, if any. Otherwise,
        returning false will cancel the request immediately. This method will only
        be called for requests initiated from the browser process.
        """
