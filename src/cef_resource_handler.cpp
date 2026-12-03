// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_resource_handler.h"

// The defaults write the out parameters, so they only run when Python doesn't
// override the method, never after it did.
class PyCefResourceHandler : public PyRefCounted<CefResourceHandler>
{
public:
    bool
    Open(CefRefPtr<CefRequest> request, bool& handle_request, CefRefPtr<CefCallback> callback) override
    {
        if (auto result = Override<bool>("Open", request, CType(handle_request), callback))
            return *result;

        return CefResourceHandler::Open(request, handle_request, callback);
    }

    bool
    ProcessRequest(CefRefPtr<CefRequest> request, CefRefPtr<CefCallback> callback) override
    {
        return Override<bool>("ProcessRequest", request, callback)
            .value_or(CefResourceHandler::ProcessRequest(request, callback));
    }

    void
    GetResponseHeaders(CefRefPtr<CefResponse> response, int64_t& response_length, CefString& redirectUrl) override
    {
        PyCefString redirect(redirectUrl);

        Override("GetResponseHeaders", response, CType(response_length), &redirect);
    }

    bool
    Skip(int64_t bytes_to_skip, int64_t& bytes_skipped, CefRefPtr<CefResourceSkipCallback> callback) override
    {
        if (auto result = Override<bool>("Skip", bytes_to_skip, CType(bytes_skipped), callback))
            return *result;

        return CefResourceHandler::Skip(bytes_to_skip, bytes_skipped, callback);
    }

    bool
    Read(void* data_out, int bytes_to_read, int& bytes_read, CefRefPtr<CefResourceReadCallback> callback) override
    {
        if (auto result = Override<bool>("Read", py::memoryview::from_memory(data_out, bytes_to_read), bytes_to_read,
                                         CType(bytes_read), callback))
            return *result;

        return CefResourceHandler::Read(data_out, bytes_to_read, bytes_read, callback);
    }

    bool
    ReadResponse(void* data_out, int bytes_to_read, int& bytes_read, CefRefPtr<CefCallback> callback) override
    {
        if (auto result = Override<bool>("ReadResponse", py::memoryview::from_memory(data_out, bytes_to_read),
                                         bytes_to_read, CType(bytes_read), callback))
            return *result;

        return CefResourceHandler::ReadResponse(data_out, bytes_to_read, bytes_read, callback);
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
    py::class_<CefResourceSkipCallback, CefRefPtr<CefResourceSkipCallback>>(m, "CefResourceSkipCallback")
        .def("Continue", &CefResourceSkipCallback::Continue);

    py::class_<CefResourceReadCallback, CefRefPtr<CefResourceReadCallback>>(m, "CefResourceReadCallback")
        .def("Continue", &CefResourceReadCallback::Continue);

    py::class_<CefResourceHandler, PyCefResourceHandler, CefRefPtr<CefResourceHandler>>(m, "CefResourceHandler")
        .def(py::init<>())
        .def("Open", [](CefResourceHandler& self, CefRefPtr<CefRequest> request, CType<bool> handle_request,
                        CefRefPtr<CefCallback> callback)
        {
            return self.Open(request, handle_request, callback);
        })
        .def("ProcessRequest", &CefResourceHandler::ProcessRequest)
        .def("GetResponseHeaders", [](CefResourceHandler& self, CefRefPtr<CefResponse> response,
                                      CType<int64_t> response_length, PyCefString& redirectUrl)
        {
            self.GetResponseHeaders(response, response_length, redirectUrl.string);
        })
        .def("Skip", [](CefResourceHandler& self, int64_t bytes_to_skip, CType<int64_t> bytes_skipped,
                        CefRefPtr<CefResourceSkipCallback> callback)
        {
            return self.Skip(bytes_to_skip, bytes_skipped, callback);
        })
        .def("Read", [](CefResourceHandler& self, py::buffer data_out, int bytes_to_read, CType<int> bytes_read,
                        CefRefPtr<CefResourceReadCallback> callback)
        {
            return self.Read(Buffer(data_out, bytes_to_read, true), bytes_to_read, bytes_read, callback);
        })
        .def("ReadResponse", [](CefResourceHandler& self, py::buffer data_out, int bytes_to_read, CType<int> bytes_read,
                                CefRefPtr<CefCallback> callback)
        {
            return self.ReadResponse(Buffer(data_out, bytes_to_read, true), bytes_to_read, bytes_read, callback);
        })
        .def("Cancel", &CefResourceHandler::Cancel);
}
