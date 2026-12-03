# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias, overload
from typing_extensions import Buffer
from ..cef_browser import CefBrowser
from ..cef_frame import CefFrame
from ..cef_process_message import CefProcessMessage
from ..cef_v8 import CefV8Context
from ..internal.cef_types import cef_process_id_t

class CefMessageRouterConfig:
    """
    Used to configure the query router. The same values must be passed to both
    CefMessageRouterBrowserSide and CefMessageRouterRendererSide. If using
    multiple router pairs make sure to choose values that do not conflict.
    """

    def __init__(self, /) -> None: ...

    js_query_function: str
    """
    Name of the JavaScript function that will be added to the 'window' object
    for sending a query. The default value is "cefQuery".
    """

    js_cancel_function: str
    """
    Name of the JavaScript function that will be added to the 'window' object
    for canceling a pending query. The default value is "cefQueryCancel".
    """

    message_size_threshold: int
    """
    Messages of size (in bytes) larger than this threshold will be sent via
    shared memory region.
    """

class CefBinaryBuffer:
    """
    This class acts as a container for managing binary data. It retains
    references to the underlying backing store, ensuring it is valid as long as
    the CefBinaryBuffer exists. This allows efficient, zero-copy access to data
    received from another process.

    This class is not designed to be thread-safe, and it is the user's
    responsibility to synchronize access from multiple threads to ensure data
    integrity.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...
    def GetData(self, /) -> memoryview:
        """
        Returns the read-only pointer to the memory. Returns nullptr if
        |GetSize()| returns zero. The returned pointer is only valid for the life
        span of this object.
        """

    def GetSize(self, /) -> int:
        """
        Returns the size of the data.
        """

class CefMessageRouterBrowserSide:
    """
    Implements the browser side of query routing. The methods of this class may
    be called on any browser process thread unless otherwise indicated.
    """

    class Callback:
        """
        Callback associated with a single pending asynchronous query. Execute the
        Success or Failure method to send an asynchronous response to the
        associated JavaScript handler. It is a runtime error to destroy a Callback
        object associated with an uncanceled query without first executing one of
        the callback methods. The methods of this class may be called on any
        browser process thread.
        """

        @overload
        def Success(self, response: str, /) -> None:
            """
            Notify the associated JavaScript onSuccess callback that the query has
            completed successfully with the specified string |response|.
            """

        @overload
        def Success(self, data: Buffer | None, size: int, /) -> None:
            """
            Notify the associated JavaScript onSuccess callback that the query has
            completed successfully with binary data. A |data| pointer to the binary
            data can be nullptr only if the |size| is 0.
            """

        def Failure(self, error_code: int, error_message: str, /) -> None:
            """
            Notify the associated JavaScript onFailure callback that the query has
            failed with the specified |error_code| and |error_message|.
            """

    class Handler:
        """
        Implement this interface to handle queries. All methods will be executed
        on the browser process UI thread.
        """

        Callback: TypeAlias = CefMessageRouterBrowserSide.Callback

        def __init__(self, /) -> None: ...
        @overload
        def OnQuery(
            self,
            browser: CefBrowser,
            frame: CefFrame,
            query_id: int,
            request: str,
            persistent: bool,
            callback: CefMessageRouterBrowserSide.Callback,
            /,
        ) -> bool:
            """
            Executed when a new query is received. |query_id| uniquely identifies
            the query for the life span of the router. Return true to handle the
            query or false to propagate the query to other registered handlers, if
            any. If no handlers return true from this method then the query will be
            automatically canceled with an error code of -1 delivered to the
            JavaScript onFailure callback. If this method returns true then a
            Callback method must be executed either in this method or asynchronously
            to complete the query.
            """

        @overload
        def OnQuery(
            self,
            browser: CefBrowser,
            frame: CefFrame,
            query_id: int,
            request: CefBinaryBuffer,
            persistent: bool,
            callback: CefMessageRouterBrowserSide.Callback,
            /,
        ) -> bool:
            """
            Executed when a new query is received. |query_id| uniquely identifies
            the query for the life span of the router. Return true to handle the
            query or false to propagate the query to other registered handlers, if
            any. If no handlers return true from this method then the query will be
            automatically canceled with an error code of -1 delivered to the
            JavaScript onFailure callback. If this method returns true then a
            Callback method must be executed either in this method or asynchronously
            to complete the query.
            """

        def OnQueryCanceled(self, browser: CefBrowser, frame: CefFrame, query_id: int, /) -> None:
            """
            Executed when a query has been canceled either explicitly using the
            JavaScript cancel function or implicitly due to browser destruction,
            navigation or renderer process termination. It will only be called for
            the single handler that returned true from OnQuery for the same
            |query_id|. No references to the associated Callback object should be
            kept after this method is called, nor should any Callback methods be
            executed.
            """

