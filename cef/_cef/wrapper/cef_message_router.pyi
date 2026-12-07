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

    @staticmethod
    def Create(config: CefMessageRouterConfig, /) -> CefMessageRouterBrowserSide:
        """
        Create a new router with the specified configuration.
        """

    def AddHandler(self, handler: CefMessageRouterBrowserSide.Handler, first: bool, /) -> bool:
        """
        Add a new query handler. If |first| is true it will be added as the first
        handler, otherwise it will be added as the last handler. Returns true if
        the handler is added successfully or false if the handler has already been
        added. Must be called on the browser process UI thread. The Handler object
        must either outlive the router or be removed before deletion.
        """

    def RemoveHandler(self, handler: CefMessageRouterBrowserSide.Handler, /) -> bool:
        """
        Remove an existing query handler. Any pending queries associated with the
        handler will be canceled. Handler::OnQueryCanceled will be called and the
        associated JavaScript onFailure callback will be executed with an error
        code of -1. Returns true if the handler is removed successfully or false
        if the handler is not found. Must be called on the browser process UI
        thread.
        """

    def CancelPending(
        self, browser: CefBrowser | None, handler: CefMessageRouterBrowserSide.Handler | None, /
    ) -> None:
        """
        Cancel all pending queries associated with either |browser| or |handler|.
        If both |browser| and |handler| are NULL all pending queries will be
        canceled. Handler::OnQueryCanceled will be called and the associated
        JavaScript onFailure callback will be executed in all cases with an error
        code of -1.
        """

    def GetPendingCount(
        self, browser: CefBrowser | None, handler: CefMessageRouterBrowserSide.Handler | None, /
    ) -> int:
        """
        Returns the number of queries currently pending for the specified
        |browser| and/or |handler|. Either or both values may be empty. Must be
        called on the browser process UI thread.
        """

    def OnBeforeClose(self, browser: CefBrowser, /) -> None:
        """
        Call from CefLifeSpanHandler::OnBeforeClose. Any pending queries
        associated with |browser| will be canceled and Handler::OnQueryCanceled
        will be called. No JavaScript callbacks will be executed since this
        indicates destruction of the browser.
        """

    def OnRenderProcessTerminated(self, browser: CefBrowser, /) -> None:
        """
        Call from CefRequestHandler::OnRenderProcessTerminated. Any pending
        queries associated with |browser| will be canceled and
        Handler::OnQueryCanceled will be called. No JavaScript callbacks will be
        executed since this indicates destruction of the context.
        """

    def OnBeforeBrowse(self, browser: CefBrowser, frame: CefFrame, /) -> None:
        """
        Call from CefRequestHandler::OnBeforeBrowse only if the navigation is
        allowed to proceed. If |frame| is the main frame then any pending queries
        associated with |browser| will be canceled and Handler::OnQueryCanceled
        will be called. No JavaScript callbacks will be executed since this
        indicates destruction of the context.
        """

    def OnProcessMessageReceived(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        source_process: cef_process_id_t,
        message: CefProcessMessage,
        /,
    ) -> bool:
        """
        Call from CefClient::OnProcessMessageReceived. Returns true if the message
        is handled by this router or false otherwise.
        """

class CefMessageRouterRendererSide:
    """
    Implements the renderer side of query routing. The methods of this class
    must be called on the render process main thread.
    """

    @staticmethod
    def Create(config: CefMessageRouterConfig, /) -> CefMessageRouterRendererSide:
        """
        Create a new router with the specified configuration.
        """

    def GetPendingCount(self, browser: CefBrowser | None, context: CefV8Context | None, /) -> int:
        """
        Returns the number of queries currently pending for the specified
        |browser| and/or |context|. Either or both values may be empty.
        """

    def OnContextCreated(
        self, browser: CefBrowser, frame: CefFrame, context: CefV8Context, /
    ) -> None:
        """
        Call from CefRenderProcessHandler::OnContextCreated. Registers the
        JavaScripts functions with the new context.
        """

    def OnContextReleased(
        self, browser: CefBrowser, frame: CefFrame, context: CefV8Context, /
    ) -> None:
        """
        Call from CefRenderProcessHandler::OnContextReleased. Any pending queries
        associated with the released context will be canceled and
        Handler::OnQueryCanceled will be called in the browser process.
        """

    def OnProcessMessageReceived(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        source_process: cef_process_id_t,
        message: CefProcessMessage,
        /,
    ) -> bool:
        """
        Call from CefRenderProcessHandler::OnProcessMessageReceived. Returns true
        if the message is handled by this router or false otherwise.
        """
