// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_client.h"

class CefClientPyToCpp : public CefPyToCppRefCounted<CefClient>
{
public:
    CefRefPtr<CefAudioHandler>
    GetAudioHandler() override
    {
        return Override<CefRefPtr<CefAudioHandler>>("GetAudioHandler").value_or(nullptr);
    }

    CefRefPtr<CefCommandHandler>
    GetCommandHandler() override
    {
        return Override<CefRefPtr<CefCommandHandler>>("GetCommandHandler").value_or(nullptr);
    }

    CefRefPtr<CefContextMenuHandler>
    GetContextMenuHandler() override
    {
        return Override<CefRefPtr<CefContextMenuHandler>>("GetContextMenuHandler")
            .value_or(nullptr);
    }

    CefRefPtr<CefDialogHandler>
    GetDialogHandler() override
    {
        return Override<CefRefPtr<CefDialogHandler>>("GetDialogHandler").value_or(nullptr);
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

    CefRefPtr<CefFindHandler>
    GetFindHandler() override
    {
        return Override<CefRefPtr<CefFindHandler>>("GetFindHandler").value_or(nullptr);
    }

    CefRefPtr<CefFocusHandler>
    GetFocusHandler() override
    {
        return Override<CefRefPtr<CefFocusHandler>>("GetFocusHandler").value_or(nullptr);
    }

    CefRefPtr<CefFrameHandler>
    GetFrameHandler() override
    {
        return Override<CefRefPtr<CefFrameHandler>>("GetFrameHandler").value_or(nullptr);
    }

    CefRefPtr<CefPermissionHandler>
    GetPermissionHandler() override
    {
        return Override<CefRefPtr<CefPermissionHandler>>("GetPermissionHandler").value_or(nullptr);
    }

    CefRefPtr<CefJSDialogHandler>
    GetJSDialogHandler() override
    {
        return Override<CefRefPtr<CefJSDialogHandler>>("GetJSDialogHandler").value_or(nullptr);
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

    CefRefPtr<CefPrintHandler>
    GetPrintHandler() override
    {
        return Override<CefRefPtr<CefPrintHandler>>("GetPrintHandler").value_or(nullptr);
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
    OnProcessMessageReceived(CefRefPtr<CefBrowser>        browser,
                             CefRefPtr<CefFrame>          frame,
                             CefProcessId                 source_process,
                             CefRefPtr<CefProcessMessage> message) override
    {
        return Override<bool>(
            "OnProcessMessageReceived",
            browser,
            frame,
            source_process,
            message)
            .value_or(false);
    }
};

void
BindCefClient(py::module_& m)
{
    py::class_<CefClient, CefClientPyToCpp, CefRefPtr<CefClient>>(m, "CefClient")
        .def(py::init<>())
        .def("GetAudioHandler",          &CefClient::GetAudioHandler)
        .def("GetCommandHandler",        &CefClient::GetCommandHandler)
        .def("GetContextMenuHandler",    &CefClient::GetContextMenuHandler)
        .def("GetDialogHandler",         &CefClient::GetDialogHandler)
        .def("GetDisplayHandler",        &CefClient::GetDisplayHandler)
        .def("GetDownloadHandler",       &CefClient::GetDownloadHandler)
        .def("GetDragHandler",           &CefClient::GetDragHandler)
        .def("GetFindHandler",           &CefClient::GetFindHandler)
        .def("GetFocusHandler",          &CefClient::GetFocusHandler)
        .def("GetFrameHandler",          &CefClient::GetFrameHandler)
        .def("GetPermissionHandler",     &CefClient::GetPermissionHandler)
        .def("GetJSDialogHandler",       &CefClient::GetJSDialogHandler)
        .def("GetKeyboardHandler",       &CefClient::GetKeyboardHandler)
        .def("GetLifeSpanHandler",       &CefClient::GetLifeSpanHandler)
        .def("GetLoadHandler",           &CefClient::GetLoadHandler)
        .def("GetPrintHandler",          &CefClient::GetPrintHandler)
        .def("GetRenderHandler",         &CefClient::GetRenderHandler)
        .def("GetRequestHandler",        &CefClient::GetRequestHandler)
        .def("OnProcessMessageReceived", &CefClient::OnProcessMessageReceived);
}
