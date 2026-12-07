// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_urlrequest.h"

class CefURLRequestClientPyToCpp : public CefPyToCppRefCounted<CefURLRequestClient>
{
public:
    void
    OnRequestComplete(CefRefPtr<CefURLRequest> request) override
    {
        Override("OnRequestComplete", request);
    }

    void
    OnUploadProgress(CefRefPtr<CefURLRequest> request,
                     int64_t                  current,
                     int64_t                  total) override
    {
        Override("OnUploadProgress", request, current, total);
    }

    void
    OnDownloadProgress(CefRefPtr<CefURLRequest> request,
                       int64_t                  current,
                       int64_t                  total) override
    {
        Override("OnDownloadProgress", request, current, total);
    }

    void
    OnDownloadData(CefRefPtr<CefURLRequest> request,
                   const void*              data,
                   size_t                   data_length) override
    {
        Override(
            "OnDownloadData",
            request,
            CefPyMemory{data, data_length, true},
            data_length);
    }

    bool
    GetAuthCredentials(bool                       isProxy,
                       const CefString&           host,
                       int                        port,
                       const CefString&           realm,
                       const CefString&           scheme,
                       CefRefPtr<CefAuthCallback> callback) override
    {
        return Override<bool>(
            "GetAuthCredentials",
            isProxy,
            host,
            port,
            realm,
            scheme,
            callback)
            .value_or(false);
    }
};

void
BindCefURLRequest(py::module_& m)
{
    py::class_<
        CefURLRequest,
        CefRefPtr<CefURLRequest>> request(m, "CefURLRequest");

    request
        .def_static("Create",     &CefURLRequest::Create)
        .def("GetRequest",        &CefURLRequest::GetRequest)
        .def("GetClient",         &CefURLRequest::GetClient)
        .def("GetRequestStatus",  &CefURLRequest::GetRequestStatus)
        .def("GetRequestError",   &CefURLRequest::GetRequestError)
        .def("GetResponse",       &CefURLRequest::GetResponse)
        .def("ResponseWasCached", &CefURLRequest::ResponseWasCached)
        .def("Cancel",            &CefURLRequest::Cancel);

    request.attr("Status")    = m.attr("cef_urlrequest_status_t");
    request.attr("ErrorCode") = m.attr("cef_errorcode_t");

    py::class_<
        CefURLRequestClient,
        CefURLRequestClientPyToCpp,
        CefRefPtr<CefURLRequestClient>>(m, "CefURLRequestClient")
        .def(py::init<>())
        .def("OnRequestComplete",  &CefURLRequestClient::OnRequestComplete)
        .def("OnUploadProgress",   &CefURLRequestClient::OnUploadProgress)
        .def("OnDownloadProgress", &CefURLRequestClient::OnDownloadProgress)
        .def("OnDownloadData",     CefPyWrap(&CefURLRequestClient::OnDownloadData))
        .def("GetAuthCredentials", &CefURLRequestClient::GetAuthCredentials);
}
