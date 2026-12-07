// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_resource_handler.h"

// CEF's defaults write the out parameters, they only run when Python doesn't override.
class CefResourceHandlerPyToCpp : public CefPyToCppRefCounted<CefResourceHandler>
{
public:
    bool
    Open(CefRefPtr<CefRequest>  request,
         bool&                  handle_request,
         CefRefPtr<CefCallback> callback) override
    {
        auto python_open = Override<bool>(
            "Open",
            request,
            CefPyOut(handle_request),
            callback);

        if (!python_open)
            return CefResourceHandler::Open(
                request,
                handle_request,
                callback);

        return *python_open;
    }

    bool
    ProcessRequest(CefRefPtr<CefRequest>  request,
                   CefRefPtr<CefCallback> callback) override
    {
        return Override<bool>(
            "ProcessRequest",
            request,
            callback)
            .value_or(false);
    }

    void
    GetResponseHeaders(CefRefPtr<CefResponse> response,
                       int64_t&               response_length,
                       CefString&             redirectUrl) override
    {
        Override(
            "GetResponseHeaders",
            response,
            CefPyOut(response_length),
            CefPyOut(redirectUrl));
    }

    bool
    Skip(int64_t                            bytes_to_skip,
         int64_t&                           bytes_skipped,
         CefRefPtr<CefResourceSkipCallback> callback) override
    {
        auto python_skip = Override<bool>(
            "Skip",
            bytes_to_skip,
            CefPyOut(bytes_skipped),
            callback);

        if (!python_skip)
            return CefResourceHandler::Skip(
                bytes_to_skip,
                bytes_skipped,
                callback);

        return *python_skip;
    }

    bool
    Read(void*                              data_out,
         int                                bytes_to_read,
         int&                               bytes_read,
         CefRefPtr<CefResourceReadCallback> callback) override
    {
        auto python_read = Override<bool>(
            "Read",
            CefPyMemory{data_out, static_cast<size_t>(bytes_to_read)},
            bytes_to_read,
            CefPyOut(bytes_read),
            callback);

        if (!python_read)
            return CefResourceHandler::Read(
                data_out,
                bytes_to_read,
                bytes_read,
                callback);

        return *python_read;
    }

    bool
    ReadResponse(void*                  data_out,
                 int                    bytes_to_read,
                 int&                   bytes_read,
                 CefRefPtr<CefCallback> callback) override
    {
        auto python_read_response = Override<bool>(
            "ReadResponse",
            CefPyMemory{data_out, static_cast<size_t>(bytes_to_read)},
            bytes_to_read,
            CefPyOut(bytes_read),
            callback);

        if (!python_read_response)
            return CefResourceHandler::ReadResponse(
                data_out,
                bytes_to_read,
                bytes_read,
                callback);

        return *python_read_response;
    }

    void
    Cancel() override
    {
        Override("Cancel");
    }
};

void
BindCefResourceHandler(py::module_& m)
{
    py::class_<
        CefResourceSkipCallback,
        CefRefPtr<CefResourceSkipCallback>>(m, "CefResourceSkipCallback")
        .def("Continue", &CefResourceSkipCallback::Continue);

    py::class_<
        CefResourceReadCallback,
        CefRefPtr<CefResourceReadCallback>>(m, "CefResourceReadCallback")
        .def("Continue", &CefResourceReadCallback::Continue);

    py::class_<
        CefResourceHandler,
        CefResourceHandlerPyToCpp,
        CefRefPtr<CefResourceHandler>>(m, "CefResourceHandler")
        .def(py::init<>())
        .def("Open",               CefPyWrap(&CefResourceHandler::Open))
        .def("ProcessRequest",     &CefResourceHandler::ProcessRequest)
        .def("GetResponseHeaders", CefPyWrap(&CefResourceHandler::GetResponseHeaders))
        .def("Skip",               CefPyWrap(&CefResourceHandler::Skip))
        .def("Read",               CefPyWrap(&CefResourceHandler::Read))
        .def("ReadResponse",       CefPyWrap(&CefResourceHandler::ReadResponse))
        .def("Cancel",             &CefResourceHandler::Cancel);
}
