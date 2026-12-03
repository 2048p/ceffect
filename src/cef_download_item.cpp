// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_download_item.h"

void
BindCefDownloadItem(py::module_& m)
{
    py::class_<CefDownloadItem, CefRefPtr<CefDownloadItem>>(m, "CefDownloadItem")
        .def("IsValid",               &CefDownloadItem::IsValid)
        .def("IsInProgress",          &CefDownloadItem::IsInProgress)
        .def("IsComplete",            &CefDownloadItem::IsComplete)
        .def("IsCanceled",            &CefDownloadItem::IsCanceled)
        .def("IsInterrupted",         &CefDownloadItem::IsInterrupted)
        .def("IsPaused",              &CefDownloadItem::IsPaused)
        .def("GetInterruptReason",    &CefDownloadItem::GetInterruptReason)
        .def("GetCurrentSpeed",       &CefDownloadItem::GetCurrentSpeed)
        .def("GetPercentComplete",    &CefDownloadItem::GetPercentComplete)
        .def("GetTotalBytes",         &CefDownloadItem::GetTotalBytes)
        .def("GetReceivedBytes",      &CefDownloadItem::GetReceivedBytes)
        .def("GetStartTime",          &CefDownloadItem::GetStartTime)
        .def("GetEndTime",            &CefDownloadItem::GetEndTime)
        .def("GetFullPath",           &CefDownloadItem::GetFullPath)
        .def("GetId",                 &CefDownloadItem::GetId)
        .def("GetURL",                &CefDownloadItem::GetURL)
        .def("GetOriginalUrl",        &CefDownloadItem::GetOriginalUrl)
        .def("GetSuggestedFileName",  &CefDownloadItem::GetSuggestedFileName)
        .def("GetContentDisposition", &CefDownloadItem::GetContentDisposition)
        .def("GetMimeType",           &CefDownloadItem::GetMimeType);
}
