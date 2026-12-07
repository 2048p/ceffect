# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

from .cef_callback import CefCallback
from .cef_request import CefRequest
from .cef_response import CefResponse
from .internal.cef_string_wrappers import CefString

class CefResourceSkipCallback:
    """
    Callback for asynchronous continuation of CefResourceHandler::Skip().
    """

    def Continue(self, bytes_skipped: int, /) -> None:
        """
        Callback for asynchronous continuation of Skip(). If |bytes_skipped| > 0
        then either Skip() will be called again until the requested number of
        bytes have been skipped or the request will proceed. If |bytes_skipped|
        <= 0 the request will fail with ERR_REQUEST_RANGE_NOT_SATISFIABLE.
        """

class CefResourceReadCallback:
    """
    Callback for asynchronous continuation of CefResourceHandler::Read().
    """

    def Continue(self, bytes_read: int, /) -> None:
        """
        Callback for asynchronous continuation of Read(). If |bytes_read| == 0
        the response will be considered complete. If |bytes_read| > 0 then Read()
        will be called again until the request is complete (based on either the
        result or the expected content length). If |bytes_read| < 0 then the
        request will fail and the |bytes_read| value will be treated as the error
        code.
        """

class CefResourceHandler:
    """
    Class used to implement a custom request handler interface. The methods of
    this class will be called on the IO thread unless otherwise indicated.
    """

    def __init__(self, /) -> None: ...
    def Open(
        self, request: CefRequest, handle_request: ctypes.c_bool, callback: CefCallback, /
    ) -> bool:
        """
        Open the response stream. To handle the request immediately set
        |handle_request| to true and return true. To decide at a later time set
        |handle_request| to false, return true, and execute |callback| to continue
        or cancel the request. To cancel the request immediately set
        |handle_request| to true and return false. This method will be called in
        sequence but not from a dedicated thread. For backwards compatibility set
        |handle_request| to false and return false and the ProcessRequest method
        will be called.
        """

    def ProcessRequest(self, request: CefRequest, callback: CefCallback, /) -> bool:
        """
        Begin processing the request. To handle the request return true and call
        CefCallback::Continue() once the response header information is available
        (CefCallback::Continue() can also be called from inside this method if
        header information is available immediately). To cancel the request return
        false.

        WARNING: This method is deprecated. Use Open instead.
        """

    def GetResponseHeaders(
        self, response: CefResponse, response_length: ctypes.c_int64, redirectUrl: CefString, /
    ) -> None:
        """
        Retrieve response header information. If the response length is not known
        set |response_length| to -1 and ReadResponse() will be called until it
        returns false. If the response length is known set |response_length|
        to a positive value and ReadResponse() will be called until it returns
        false or the specified number of bytes have been read. Use the |response|
        object to set the mime type, http status code and other optional header
        values. To redirect the request to a new URL set |redirectUrl| to the new
        URL. |redirectUrl| can be either a relative or fully qualified URL.
        It is also possible to set |response| to a redirect http status code
        and pass the new URL via a Location header. Likewise with |redirectUrl| it
        is valid to set a relative or fully qualified URL as the Location header
        value. If an error occured while setting up the request you can call
        SetError() on |response| to indicate the error condition.
        """

    def Skip(
        self,
        bytes_to_skip: int,
        bytes_skipped: ctypes.c_int64,
        callback: CefResourceSkipCallback,
        /,
    ) -> bool:
        """
        Skip response data when requested by a Range header. Skip over and discard
        |bytes_to_skip| bytes of response data. If data is available immediately
        set |bytes_skipped| to the number of bytes skipped and return true. To
        read the data at a later time set |bytes_skipped| to 0, return true and
        execute |callback| when the data is available. To indicate failure set
        |bytes_skipped| to < 0 (e.g. -2 for ERR_FAILED) and return false. This
        method will be called in sequence but not from a dedicated thread.
        """

    def Read(
        self,
        data_out: memoryview,
        bytes_to_read: int,
        bytes_read: ctypes.c_int,
        callback: CefResourceReadCallback,
        /,
    ) -> bool:
        """
        Read response data. If data is available immediately copy up to
        |bytes_to_read| bytes into |data_out|, set |bytes_read| to the number of
        bytes copied, and return true. To read the data at a later time keep a
        pointer to |data_out|, set |bytes_read| to 0, return true and execute
        |callback| when the data is available (|data_out| will remain valid until
        the callback is executed). To indicate response completion set
        |bytes_read| to 0 and return false. To indicate failure set |bytes_read|
        to < 0 (e.g. -2 for ERR_FAILED) and return false. This method will be
        called in sequence but not from a dedicated thread. For backwards
        compatibility set |bytes_read| to -1 and return false and the ReadResponse
        method will be called.
        """

    def ReadResponse(
        self,
        data_out: memoryview,
        bytes_to_read: int,
        bytes_read: ctypes.c_int,
        callback: CefCallback,
        /,
    ) -> bool:
        """
        Read response data. If data is available immediately copy up to
        |bytes_to_read| bytes into |data_out|, set |bytes_read| to the number of
        bytes copied, and return true. To read the data at a later time set
        |bytes_read| to 0, return true and call CefCallback::Continue() when the
        data is available. To indicate response completion return false.

        WARNING: This method is deprecated. Use Skip and Read instead.
        """

    def Cancel(self, /) -> None:
        """
        Request processing has been canceled.
        """
