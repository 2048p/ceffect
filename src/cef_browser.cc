// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_browser.h"
#include "include/cef_client.h"
#include "include/cef_devtools_message_observer.h"

class CefRunFileDialogCallbackPyToCpp : public CefPyToCppRefCounted<CefRunFileDialogCallback>
{
public:
    void
    OnFileDialogDismissed(const std::vector<CefString>& file_paths) override
    {
        Override("OnFileDialogDismissed", file_paths);
    }
};

class CefNavigationEntryVisitorPyToCpp : public CefPyToCppRefCounted<CefNavigationEntryVisitor>
{
public:
    bool
    Visit(CefRefPtr<CefNavigationEntry> entry,
          bool                          current,
          int                           index,
          int                           total) override
    {
        return Override<bool>(
            "Visit",
            entry,
            current,
            index,
            total)
            .value_or(false);
    }
};

class CefPdfPrintCallbackPyToCpp : public CefPyToCppRefCounted<CefPdfPrintCallback>
{
public:
    void
    OnPdfPrintFinished(const CefString& path, bool ok) override
    {
        Override("OnPdfPrintFinished", path, ok);
    }
};

class CefDownloadImageCallbackPyToCpp : public CefPyToCppRefCounted<CefDownloadImageCallback>
{
public:
    void
    OnDownloadImageFinished(const CefString&    image_url,
                            int                 http_status_code,
                            CefRefPtr<CefImage> image) override
    {
        Override("OnDownloadImageFinished", image_url, http_status_code, image);
    }
};

void
BindCefBrowser(py::module_& m)
{
    py::class_<
        CefRunFileDialogCallback,
        CefRunFileDialogCallbackPyToCpp,
        CefRefPtr<CefRunFileDialogCallback>>(
        m, "CefRunFileDialogCallback")
        .def(py::init<>())
        .def("OnFileDialogDismissed", &CefRunFileDialogCallback::OnFileDialogDismissed);

    py::class_<
        CefNavigationEntryVisitor,
        CefNavigationEntryVisitorPyToCpp,
        CefRefPtr<CefNavigationEntryVisitor>>(
        m, "CefNavigationEntryVisitor")
        .def(py::init<>())
        .def("Visit", &CefNavigationEntryVisitor::Visit);

    py::class_<
        CefPdfPrintCallback,
        CefPdfPrintCallbackPyToCpp,
        CefRefPtr<CefPdfPrintCallback>>(m, "CefPdfPrintCallback")
        .def(py::init<>())
        .def("OnPdfPrintFinished", &CefPdfPrintCallback::OnPdfPrintFinished);

    py::class_<
        CefDownloadImageCallback,
        CefDownloadImageCallbackPyToCpp,
        CefRefPtr<CefDownloadImageCallback>>(
        m, "CefDownloadImageCallback")
        .def(py::init<>())
        .def("OnDownloadImageFinished", &CefDownloadImageCallback::OnDownloadImageFinished);

    py::class_<CefBrowser, CefRefPtr<CefBrowser>>(m, "CefBrowser")
        .def("IsValid",              &CefBrowser::IsValid)
        .def("GetHost",              &CefBrowser::GetHost)
        .def("CanGoBack",            &CefBrowser::CanGoBack)
        .def("GoBack",               &CefBrowser::GoBack)
        .def("CanGoForward",         &CefBrowser::CanGoForward)
        .def("GoForward",            &CefBrowser::GoForward)
        .def("IsLoading",            &CefBrowser::IsLoading)
        .def("Reload",               &CefBrowser::Reload)
        .def("ReloadIgnoreCache",    &CefBrowser::ReloadIgnoreCache)
        .def("StopLoad",             &CefBrowser::StopLoad)
        .def("GetIdentifier",        &CefBrowser::GetIdentifier)
        .def("IsSame",               &CefBrowser::IsSame)
        .def("IsPopup",              &CefBrowser::IsPopup)
        .def("HasDocument",          &CefBrowser::HasDocument)
        .def("GetMainFrame",         &CefBrowser::GetMainFrame)
        .def("GetFocusedFrame",      &CefBrowser::GetFocusedFrame)
        .def("GetFrameByIdentifier", &CefBrowser::GetFrameByIdentifier)
        .def("GetFrameByName",       &CefBrowser::GetFrameByName)
        .def("GetFrameCount",        &CefBrowser::GetFrameCount)
        .def("GetFrameIdentifiers",  CefPyWrap(&CefBrowser::GetFrameIdentifiers))
        .def("GetFrameNames",        CefPyWrap(&CefBrowser::GetFrameNames));

    py::class_<CefBrowserHost, CefRefPtr<CefBrowserHost>> host(m, "CefBrowserHost");

    host
        .def_static("CreateBrowser",          &CefBrowserHost::CreateBrowser)
        .def_static("CreateBrowserSync",      &CefBrowserHost::CreateBrowserSync)
        .def_static("GetBrowserByIdentifier", &CefBrowserHost::GetBrowserByIdentifier)
        .def("GetBrowser",                    &CefBrowserHost::GetBrowser)
        .def("CloseBrowser",                  &CefBrowserHost::CloseBrowser)
        .def("TryCloseBrowser",               &CefBrowserHost::TryCloseBrowser)
        .def("IsReadyToBeClosed",             &CefBrowserHost::IsReadyToBeClosed)
        .def("SetFocus",                      &CefBrowserHost::SetFocus)
        .def("GetWindowHandle",               &CefBrowserHost::GetWindowHandle)
        .def("GetOpenerWindowHandle",         &CefBrowserHost::GetOpenerWindowHandle)
        .def("GetOpenerIdentifier",           &CefBrowserHost::GetOpenerIdentifier)
        .def("HasView",                       &CefBrowserHost::HasView)
        .def("GetClient",                     &CefBrowserHost::GetClient)
        .def("GetRequestContext",             &CefBrowserHost::GetRequestContext)
        .def("CanZoom",                       &CefBrowserHost::CanZoom)
        .def("Zoom",                          &CefBrowserHost::Zoom)
        .def("GetDefaultZoomLevel",           &CefBrowserHost::GetDefaultZoomLevel)
        .def("GetZoomLevel",                  &CefBrowserHost::GetZoomLevel)
        .def("SetZoomLevel",                  &CefBrowserHost::SetZoomLevel)
        .def("RunFileDialog",                 &CefBrowserHost::RunFileDialog)
        .def("StartDownload",                 &CefBrowserHost::StartDownload)
        .def("DownloadImage",                 &CefBrowserHost::DownloadImage)
        .def("Print",                         &CefBrowserHost::Print)
        .def("PrintToPDF",                    &CefBrowserHost::PrintToPDF)
        .def("Find",                          &CefBrowserHost::Find)
        .def("StopFinding",                   &CefBrowserHost::StopFinding)
        .def("ShowDevTools",                  &CefBrowserHost::ShowDevTools)
        .def("CloseDevTools",                 &CefBrowserHost::CloseDevTools)
        .def("HasDevTools",                   &CefBrowserHost::HasDevTools)
        .def("SendDevToolsMessage",           CefPyWrap(&CefBrowserHost::SendDevToolsMessage))
        .def("ExecuteDevToolsMethod",         &CefBrowserHost::ExecuteDevToolsMethod)
        .def("AddDevToolsMessageObserver",    &CefBrowserHost::AddDevToolsMessageObserver)
        .def("GetNavigationEntries",          &CefBrowserHost::GetNavigationEntries)
        .def("ReplaceMisspelling",            &CefBrowserHost::ReplaceMisspelling)
        .def("AddWordToDictionary",           &CefBrowserHost::AddWordToDictionary)
        .def("IsWindowRenderingDisabled",     &CefBrowserHost::IsWindowRenderingDisabled)
        .def("WasResized",                    &CefBrowserHost::WasResized)
        .def("WasHidden",                     &CefBrowserHost::WasHidden)
        .def("NotifyScreenInfoChanged",       &CefBrowserHost::NotifyScreenInfoChanged)
        .def("Invalidate",                    &CefBrowserHost::Invalidate)
        .def("SendExternalBeginFrame",        &CefBrowserHost::SendExternalBeginFrame)
        .def("SendKeyEvent",                  &CefBrowserHost::SendKeyEvent)
        .def("SendMouseClickEvent",           &CefBrowserHost::SendMouseClickEvent)
        .def("SendMouseMoveEvent",            &CefBrowserHost::SendMouseMoveEvent)
        .def("SendMouseWheelEvent",           &CefBrowserHost::SendMouseWheelEvent)
        .def("SendCaptureLostEvent",          &CefBrowserHost::SendCaptureLostEvent)
        .def("NotifyMoveOrResizeStarted",     &CefBrowserHost::NotifyMoveOrResizeStarted)
        .def("GetWindowlessFrameRate",        &CefBrowserHost::GetWindowlessFrameRate)
        .def("SetWindowlessFrameRate",        &CefBrowserHost::SetWindowlessFrameRate)
        .def("ImeFinishComposingText",        &CefBrowserHost::ImeFinishComposingText)
        .def("ImeCancelComposition",          &CefBrowserHost::ImeCancelComposition)
        .def("DragTargetDragEnter",           &CefBrowserHost::DragTargetDragEnter)
        .def("DragTargetDragOver",            &CefBrowserHost::DragTargetDragOver)
        .def("DragTargetDragLeave",           &CefBrowserHost::DragTargetDragLeave)
        .def("DragTargetDrop",                &CefBrowserHost::DragTargetDrop)
        .def("DragSourceEndedAt",             &CefBrowserHost::DragSourceEndedAt)
        .def("DragSourceSystemDragEnded",     &CefBrowserHost::DragSourceSystemDragEnded)
        .def("GetVisibleNavigationEntry",     &CefBrowserHost::GetVisibleNavigationEntry)
        .def("SetAccessibilityState",         &CefBrowserHost::SetAccessibilityState)
        .def("SetAudioMuted",                 &CefBrowserHost::SetAudioMuted)
        .def("IsAudioMuted",                  &CefBrowserHost::IsAudioMuted)
        .def("IsFullscreen",                  &CefBrowserHost::IsFullscreen)
        .def("ExitFullscreen",                &CefBrowserHost::ExitFullscreen)
        .def("CanExecuteChromeCommand",       &CefBrowserHost::CanExecuteChromeCommand)
        .def("ExecuteChromeCommand",          &CefBrowserHost::ExecuteChromeCommand)
        .def("IsRenderProcessUnresponsive",   &CefBrowserHost::IsRenderProcessUnresponsive)
        .def("GetRuntimeStyle",               &CefBrowserHost::GetRuntimeStyle)
        .def("SetAxViewportCollapse",         &CefBrowserHost::SetAxViewportCollapse);

    host.attr("DragOperationsMask") = m.attr("cef_drag_operations_mask_t");
    host.attr("FileDialogMode")     = m.attr("cef_file_dialog_mode_t");
    host.attr("PaintElementType")   = m.attr("cef_paint_element_type_t");
    host.attr("MouseButtonType")    = m.attr("cef_mouse_button_type_t");
}
