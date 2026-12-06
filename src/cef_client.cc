// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_client.h"

class CefClientPyToCpp : public CefPyToCppRefCounted<CefClient>
{
public:
    CefRefPtr<CefContextMenuHandler>
    GetContextMenuHandler() override
    {
        return Override<CefRefPtr<CefContextMenuHandler>>("GetContextMenuHandler").value_or(nullptr);
    }

    CefRefPtr<CefDisplayHandler>
    GetDisplayHandler() override
    {
        return Override<CefRefPtr<CefDisplayHandler>>("GetDisplayHandler").value_or(nullptr);
    }

    CefRefPtr<CefDownloadHandler>
    GetDownloadHandler() override
    {
        return Override<CefRefPtr<CefDownloadHandler>>("GetDownloadHandler").value_or(nullptr);
    }

    CefRefPtr<CefDragHandler>
    GetDragHandler() override
    {
        return Override<CefRefPtr<CefDragHandler>>("GetDragHandler").value_or(nullptr);
    }

    CefRefPtr<CefFocusHandler>
    GetFocusHandler() override
    {
        return Override<CefRefPtr<CefFocusHandler>>("GetFocusHandler").value_or(nullptr);
    }

    CefRefPtr<CefKeyboardHandler>
    GetKeyboardHandler() override
    {
        return Override<CefRefPtr<CefKeyboardHandler>>("GetKeyboardHandler").value_or(nullptr);
    }

    CefRefPtr<CefLifeSpanHandler>
    GetLifeSpanHandler() override
    {
        return Override<CefRefPtr<CefLifeSpanHandler>>("GetLifeSpanHandler").value_or(nullptr);
    }

    CefRefPtr<CefLoadHandler>
    GetLoadHandler() override
    {
        return Override<CefRefPtr<CefLoadHandler>>("GetLoadHandler").value_or(nullptr);
    }

    CefRefPtr<CefRenderHandler>
    GetRenderHandler() override
    {
        return Override<CefRefPtr<CefRenderHandler>>("GetRenderHandler").value_or(nullptr);
    }

    CefRefPtr<CefRequestHandler>
    GetRequestHandler() override
    {
        return Override<CefRefPtr<CefRequestHandler>>("GetRequestHandler").value_or(nullptr);
    }

    bool
    OnProcessMessageReceived(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, CefProcessId source_process,
                             CefRefPtr<CefProcessMessage> message) override
    {
        return Override<bool>("OnProcessMessageReceived", browser, frame, source_process, message).value_or(false);
    }
};

void
BindCefClient(py::module_& m)
{
    py::class_<CefClient, CefClientPyToCpp, CefRefPtr<CefClient>>(m, "CefClient")
        .def(py::init<>())
        .def("GetContextMenuHandler",    &CefClient::GetContextMenuHandler)
        .def("GetDisplayHandler",        &CefClient::GetDisplayHandler)
        .def("GetDownloadHandler",       &CefClient::GetDownloadHandler)
        .def("GetDragHandler",           &CefClient::GetDragHandler)
        .def("GetFocusHandler",          &CefClient::GetFocusHandler)
        .def("GetKeyboardHandler",       &CefClient::GetKeyboardHandler)
        .def("GetLifeSpanHandler",       &CefClient::GetLifeSpanHandler)
        .def("GetLoadHandler",           &CefClient::GetLoadHandler)
        .def("GetRenderHandler",         &CefClient::GetRenderHandler)
        .def("GetRequestHandler",        &CefClient::GetRequestHandler)
        .def("OnProcessMessageReceived", &CefClient::OnProcessMessageReceived);
}
