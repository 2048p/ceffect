// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_server.h"

class CefServerHandlerPyToCpp : public CefPyToCppRefCounted<CefServerHandler>
{
public:
    void
    OnServerCreated(CefRefPtr<CefServer> server) override
    {
        Override("OnServerCreated", server);
    }

    void
    OnServerDestroyed(CefRefPtr<CefServer> server) override
    {
        Override("OnServerDestroyed", server);
    }

    void
    OnClientConnected(CefRefPtr<CefServer> server, int connection_id) override
    {
        Override("OnClientConnected", server, connection_id);
    }

    void
    OnClientDisconnected(CefRefPtr<CefServer> server, int connection_id) override
    {
        Override("OnClientDisconnected", server, connection_id);
    }

    void
    OnHttpRequest(CefRefPtr<CefServer>  server,
                  int                   connection_id,
                  const CefString&      client_address,
                  CefRefPtr<CefRequest> request) override
    {
        Override("OnHttpRequest", server, connection_id, client_address, request);
    }

    void
    OnWebSocketRequest(CefRefPtr<CefServer>   server,
                       int                    connection_id,
                       const CefString&       client_address,
                       CefRefPtr<CefRequest>  request,
                       CefRefPtr<CefCallback> callback) override
    {
        Override(
            "OnWebSocketRequest",
            server,
            connection_id,
            client_address,
            request,
            callback);
    }

    void
    OnWebSocketConnected(CefRefPtr<CefServer> server, int connection_id) override
    {
        Override("OnWebSocketConnected", server, connection_id);
    }

    void
    OnWebSocketMessage(CefRefPtr<CefServer> server,
                       int                  connection_id,
                       const void*          data,
                       size_t               data_size) override
    {
        Override(
            "OnWebSocketMessage",
            server,
            connection_id,
            CefPyMemory{data, data_size, true},
            data_size);
    }
};

void
BindCefServer(py::module_& m)
{
    py::class_<CefServer, CefRefPtr<CefServer>> server(m, "CefServer");

    server
        .def_static("CreateServer",  &CefServer::CreateServer)
        .def("GetTaskRunner",        &CefServer::GetTaskRunner)
        .def("Shutdown",             &CefServer::Shutdown)
        .def("IsRunning",            &CefServer::IsRunning)
        .def("GetAddress",           &CefServer::GetAddress)
        .def("HasConnection",        &CefServer::HasConnection)
        .def("IsValidConnection",    &CefServer::IsValidConnection)
        .def("SendHttp200Response",  CefPyWrap(&CefServer::SendHttp200Response))
        .def("SendHttp404Response",  &CefServer::SendHttp404Response)
        .def("SendHttp500Response",  &CefServer::SendHttp500Response)
        .def("SendHttpResponse",     &CefServer::SendHttpResponse)
        .def("SendRawData",          CefPyWrap(&CefServer::SendRawData))
        .def("CloseConnection",      &CefServer::CloseConnection)
        .def("SendWebSocketMessage", CefPyWrap(&CefServer::SendWebSocketMessage));

    server.attr("HeaderMap") = m.attr("CefRequest").attr("HeaderMap");

    py::class_<CefServerHandler, CefServerHandlerPyToCpp, CefRefPtr<CefServerHandler>>(m, "CefServerHandler")
        .def(py::init<>())
        .def("OnServerCreated",      &CefServerHandler::OnServerCreated)
        .def("OnServerDestroyed",    &CefServerHandler::OnServerDestroyed)
        .def("OnClientConnected",    &CefServerHandler::OnClientConnected)
        .def("OnClientDisconnected", &CefServerHandler::OnClientDisconnected)
        .def("OnHttpRequest",        &CefServerHandler::OnHttpRequest)
        .def("OnWebSocketRequest",   &CefServerHandler::OnWebSocketRequest)
        .def("OnWebSocketConnected", &CefServerHandler::OnWebSocketConnected)
        .def("OnWebSocketMessage",   CefPyWrap(&CefServerHandler::OnWebSocketMessage));
}
