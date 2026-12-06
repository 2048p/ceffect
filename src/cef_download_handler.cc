// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_download_handler.h"

class CefDownloadHandlerPyToCpp : public CefPyToCppRefCounted<CefDownloadHandler>
{
public:
    bool
    CanDownload(CefRefPtr<CefBrowser> browser,
                const CefString&      url,
                const CefString&      request_method) override
    {
        return Override<bool>(
            "CanDownload",
            browser,
            url,
            request_method)
            .value_or(true);
    }

    bool
    OnBeforeDownload(CefRefPtr<CefBrowser>                browser,
                     CefRefPtr<CefDownloadItem>           download_item,
                     const CefString&                     suggested_name,
                     CefRefPtr<CefBeforeDownloadCallback> callback) override
    {
        return Override<bool>(
            "OnBeforeDownload",
            browser,
            download_item,
            suggested_name,
            callback)
            .value_or(false);
    }

    void
    OnDownloadUpdated(CefRefPtr<CefBrowser>              browser,
                      CefRefPtr<CefDownloadItem>         download_item,
                      CefRefPtr<CefDownloadItemCallback> callback) override
    {
        Override("OnDownloadUpdated", browser, download_item, callback);
    }
};

void
BindCefDownloadHandler(py::module_& m)
{
    py::class_<
        CefBeforeDownloadCallback,
        CefRefPtr<CefBeforeDownloadCallback>>(m, "CefBeforeDownloadCallback")
        .def("Continue", &CefBeforeDownloadCallback::Continue);

    py::class_<
        CefDownloadItemCallback,
        CefRefPtr<CefDownloadItemCallback>>(m, "CefDownloadItemCallback")
        .def("Cancel", &CefDownloadItemCallback::Cancel)
        .def("Pause",  &CefDownloadItemCallback::Pause)
        .def("Resume", &CefDownloadItemCallback::Resume);

    py::class_<
        CefDownloadHandler,
        CefDownloadHandlerPyToCpp,
        CefRefPtr<CefDownloadHandler>>(m, "CefDownloadHandler")
        .def(py::init<>())
        .def("CanDownload",       &CefDownloadHandler::CanDownload)
        .def("OnBeforeDownload",  &CefDownloadHandler::OnBeforeDownload)
        .def("OnDownloadUpdated", &CefDownloadHandler::OnDownloadUpdated);
}
