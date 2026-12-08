# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from typing_extensions import Buffer

from .cef_callback import CefCallback
from .cef_request import CefRequest
from .cef_task import CefTaskRunner

class CefServer:
    """
    Class representing a server that supports HTTP and WebSocket requests.
    Server capacity is limited and is intended to handle only a small number of
    simultaneous connections (e.g. for communicating between applications on
    localhost). The methods of this class are safe to call from any thread in
    the brower process unless otherwise indicated.
    """

    HeaderMap: TypeAlias = list[tuple[str, str]]

    @staticmethod
    def CreateServer(address: str, port: int, backlog: int, handler: CefServerHandler, /) -> None:
        """
        Create a new server that binds to |address| and |port|. |address| must be
        a valid IPv4 or IPv6 address (e.g. 127.0.0.1 or ::1) and |port| must be a
        port number outside of the reserved range (e.g. between 1025 and 65535 on
        most platforms). |backlog| is the maximum number of pending connections.
        A new thread will be created for each CreateServer call (the "dedicated
        server thread"). It is therefore recommended to use a different
        CefServerHandler instance for each CreateServer call to avoid thread
        safety issues in the CefServerHandler implementation. The
        CefServerHandler::OnServerCreated method will be called on the dedicated
        server thread to report success or failure. See
        CefServerHandler::OnServerCreated documentation for a description of
        server lifespan.
        """

    def GetTaskRunner(self, /) -> CefTaskRunner:
        """
        Returns the task runner for the dedicated server thread.
        """

    def Shutdown(self, /) -> None:
        """
        Stop the server and shut down the dedicated server thread. See
        CefServerHandler::OnServerCreated documentation for a description of
        server lifespan.
        """

    def IsRunning(self, /) -> bool:
        """
        Returns true if the server is currently running and accepting incoming
        connections. See CefServerHandler::OnServerCreated documentation for a
        description of server lifespan. This method must be called on the
        dedicated server thread.
        """

    def GetAddress(self, /) -> str:
        """
        Returns the server address including the port number.
        """

    def HasConnection(self, /) -> bool:
        """
        Returns true if the server currently has a connection. This method must be
        called on the dedicated server thread.
        """

    def IsValidConnection(self, connection_id: int, /) -> bool:
        """
        Returns true if |connection_id| represents a valid connection. This method
        must be called on the dedicated server thread.
        """

    def SendHttp200Response(self, connection_id: int, content_type: str, data: Buffer, data_size: int, /) -> None:
        """
        Send an HTTP 200 "OK" response to the connection identified by
        |connection_id|. |content_type| is the response content type (e.g.
        "text/html"), |data| is the response content, and |data_size| is the size
        of |data| in bytes. The contents of |data| will be copied. The connection
        will be closed automatically after the response is sent.
        """

    def SendHttp404Response(self, connection_id: int, /) -> None:
        """
        Send an HTTP 404 "Not Found" response to the connection identified by
        |connection_id|. The connection will be closed automatically after the
        response is sent.
        """

    def SendHttp500Response(self, connection_id: int, error_message: str, /) -> None:
        """
        Send an HTTP 500 "Internal Server Error" response to the connection
        identified by |connection_id|. |error_message| is the associated error
        message. The connection will be closed automatically after the response is
        sent.
        """

    def SendHttpResponse(
        self,
        connection_id: int,
        response_code: int,
        content_type: str,
        content_length: int,
        extra_headers: list[tuple[str, str]],
        /,
    ) -> None:
        """
        Send a custom HTTP response to the connection identified by
        |connection_id|. |response_code| is the HTTP response code sent in the
        status line (e.g. 200), |content_type| is the response content type sent
        as the "Content-Type" header (e.g. "text/html"), |content_length| is the
        expected content length, and |extra_headers| is the map of extra response
        headers. If |content_length| is >= 0 then the "Content-Length" header will
        be sent. If |content_length| is 0 then no content is expected and the
        connection will be closed automatically after the response is sent. If
        |content_length| is < 0 then no "Content-Length" header will be sent and
        the client will continue reading until the connection is closed. Use the
        SendRawData method to send the content, if applicable, and call
        CloseConnection after all content has been sent.
        """

    def SendRawData(self, connection_id: int, data: Buffer, data_size: int, /) -> None:
        """
        Send raw data directly to the connection identified by |connection_id|.
        |data| is the raw data and |data_size| is the size of |data| in bytes.
        The contents of |data| will be copied. No validation of |data| is
        performed internally so the client should be careful to send the amount
        indicated by the "Content-Length" header, if specified. See
        SendHttpResponse documentation for intended usage.
        """

    def CloseConnection(self, connection_id: int, /) -> None:
        """
        Close the connection identified by |connection_id|. See SendHttpResponse
        documentation for intended usage.
        """

    def SendWebSocketMessage(self, connection_id: int, data: Buffer, data_size: int, /) -> None:
        """
        Send a WebSocket message to the connection identified by |connection_id|.
        |data| is the response content and |data_size| is the size of |data| in
        bytes. The contents of |data| will be copied. See
        CefServerHandler::OnWebSocketRequest documentation for intended usage.
        """

class CefServerHandler:
    """
    Implement this interface to handle HTTP server requests. A new thread will
    be created for each CefServer::CreateServer call (the "dedicated server
    thread"), and the methods of this class will be called on that thread. It is
    therefore recommended to use a different CefServerHandler instance for each
    CefServer::CreateServer call to avoid thread safety issues in the
    CefServerHandler implementation.
    """

    def __init__(self, /) -> None: ...
    def OnServerCreated(self, server: CefServer, /) -> None:
        """
        Called when |server| is created. If the server was started successfully
        then CefServer::IsRunning will return true. The server will continue
        running until CefServer::Shutdown is called, after which time
        OnServerDestroyed will be called. If the server failed to start then
        OnServerDestroyed will be called immediately after this method returns.
        """

    def OnServerDestroyed(self, server: CefServer, /) -> None:
        """
        Called when |server| is destroyed. The server thread will be stopped after
        this method returns. The client should release any references to |server|
        when this method is called. See OnServerCreated documentation for a
        description of server lifespan.
        """

    def OnClientConnected(self, server: CefServer, connection_id: int, /) -> None:
        """
        Called when a client connects to |server|. |connection_id| uniquely
        identifies the connection. Each call to this method will have a matching
        call to OnClientDisconnected.
        """

    def OnClientDisconnected(self, server: CefServer, connection_id: int, /) -> None:
        """
        Called when a client disconnects from |server|. |connection_id| uniquely
        identifies the connection. The client should release any data associated
        with |connection_id| when this method is called and |connection_id| should
        no longer be passed to CefServer methods. Disconnects can originate from
        either the client or the server. For example, the server will disconnect
        automatically after a CefServer::SendHttpXXXResponse method is called.
        """

    def OnHttpRequest(self, server: CefServer, connection_id: int, client_address: str, request: CefRequest, /) -> None:
        """
        Called when |server| receives an HTTP request. |connection_id| uniquely
        identifies the connection, |client_address| is the requesting IPv4 or IPv6
        client address including port number, and |request| contains the request
        contents (URL, method, headers and optional POST data). Call CefServer
        methods either synchronously or asynchronusly to send a response.
        """

    def OnWebSocketRequest(
        self, server: CefServer, connection_id: int, client_address: str, request: CefRequest, callback: CefCallback, /
    ) -> None:
        """
        Called when |server| receives a WebSocket request. |connection_id|
        uniquely identifies the connection, |client_address| is the requesting
        IPv4 or IPv6 client address including port number, and |request| contains
        the request contents (URL, method, headers and optional POST data).
        Execute |callback| either synchronously or asynchronously to accept or
        decline the WebSocket connection. If the request is accepted then
        OnWebSocketConnected will be called after the WebSocket has connected and
        incoming messages will be delivered to the OnWebSocketMessage callback. If
        the request is declined then the client will be disconnected and
        OnClientDisconnected will be called. Call the
        CefServer::SendWebSocketMessage method after receiving the
        OnWebSocketConnected callback to respond with WebSocket messages.
        """

    def OnWebSocketConnected(self, server: CefServer, connection_id: int, /) -> None:
        """
        Called after the client has accepted the WebSocket connection for |server|
        and |connection_id| via the OnWebSocketRequest callback. See
        OnWebSocketRequest documentation for intended usage.
        """

    def OnWebSocketMessage(self, server: CefServer, connection_id: int, data: memoryview, data_size: int, /) -> None:
        """
        Called when |server| receives an WebSocket message. |connection_id|
        uniquely identifies the connection, |data| is the message content and
        |data_size| is the size of |data| in bytes. Do not keep a reference to
        |data| outside of this method. See OnWebSocketRequest documentation for
        intended usage.
        """
