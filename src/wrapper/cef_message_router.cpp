// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_message_router.h"

using BrowserSide = CefMessageRouterBrowserSide;
using Callback    = BrowserSide::Callback;
using Handler     = BrowserSide::Handler;

class PyHandler : public Handler
{
public:
    bool
    OnQuery(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, int64_t query_id, const CefString& request,
            bool persistent, CefRefPtr<Callback> callback) override
    {
        return CallOverride<bool>(static_cast<const Handler*>(this), "OnQuery", browser, frame, query_id, request,
                                  persistent, callback)
            .value_or(false);
    }

    // The request can't be changed, Python gets it read-only.
    bool
    OnQuery(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, int64_t query_id,
            CefRefPtr<const CefBinaryBuffer> request, bool persistent, CefRefPtr<Callback> callback) override
    {
        CefRefPtr<CefBinaryBuffer> buffer = const_cast<CefBinaryBuffer*>(request.get());

        return CallOverride<bool>(static_cast<const Handler*>(this), "OnQuery", browser, frame, query_id, buffer,
                                  persistent, callback)
            .value_or(false);
    }

    void
    OnQueryCanceled(CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, int64_t query_id) override
    {
        CallOverride(static_cast<const Handler*>(this), "OnQueryCanceled", browser, frame, query_id);
    }
};

void
BindCefMessageRouter(py::module_& m)
{
    py::class_<CefMessageRouterConfig>(m, "CefMessageRouterConfig")
        .def(py::init<>())
        .def_readwrite("js_query_function",      &CefMessageRouterConfig::js_query_function)
        .def_readwrite("js_cancel_function",     &CefMessageRouterConfig::js_cancel_function)
        .def_readwrite("message_size_threshold", &CefMessageRouterConfig::message_size_threshold);

    // The data is the buffer's own, a memoryview of it keeps the buffer alive.
    py::class_<CefBinaryBuffer, CefRefPtr<CefBinaryBuffer>>(m, "CefBinaryBuffer", py::buffer_protocol())
        .def_buffer([](CefBinaryBuffer& self)
        {
            return py::buffer_info(self.GetData(), 1, "B", static_cast<py::ssize_t>(self.GetSize()), true);
        })
        .def("GetData", [](py::object self) { return py::memoryview(self); })
        .def("GetSize", &CefBinaryBuffer::GetSize);

    py::class_<BrowserSide, CefRefPtr<BrowserSide>> browser(m, "CefMessageRouterBrowserSide");

    py::class_<Callback, CefRefPtr<Callback>>(browser, "Callback")
        .def("Success", py::overload_cast<const CefString&>(&Callback::Success))
        .def("Success", [](Callback& self, py::buffer data, size_t size)
        {
            self.Success(Buffer(data, size, false), size);
        })
        .def("Failure", &Callback::Failure);

    py::class_<Handler, PyHandler> handler(browser, "Handler");

    handler
        .def(py::init<>())
        .def("OnQuery", py::overload_cast<CefRefPtr<CefBrowser>, CefRefPtr<CefFrame>, int64_t, const CefString&, bool,
                                          CefRefPtr<Callback>>(&Handler::OnQuery))
        .def("OnQuery", [](Handler& self, CefRefPtr<CefBrowser> browser, CefRefPtr<CefFrame> frame, int64_t query_id,
                           CefRefPtr<CefBinaryBuffer> request, bool persistent, CefRefPtr<Callback> callback)
        {
            return self.OnQuery(browser, frame, query_id, request, persistent, callback);
        })
        .def("OnQueryCanceled", &Handler::OnQueryCanceled);

    handler.attr("Callback") = browser.attr("Callback");

    // The router only points to its handlers, like in C++ they have to outlive it,
    // here its Python side keeps them alive.
    browser
        .def_static("Create",               &BrowserSide::Create)
        .def("AddHandler",                  &BrowserSide::AddHandler, py::keep_alive<1, 2>())
        .def("RemoveHandler",               &BrowserSide::RemoveHandler)
        .def("CancelPending",               &BrowserSide::CancelPending)
        .def("GetPendingCount",             &BrowserSide::GetPendingCount)
        .def("OnBeforeClose",               &BrowserSide::OnBeforeClose)
        .def("OnRenderProcessTerminated",   &BrowserSide::OnRenderProcessTerminated)
        .def("OnBeforeBrowse",              &BrowserSide::OnBeforeBrowse)
        .def("OnProcessMessageReceived",    &BrowserSide::OnProcessMessageReceived);

    py::class_<CefMessageRouterRendererSide, CefRefPtr<CefMessageRouterRendererSide>>(m, "CefMessageRouterRendererSide")
        .def_static("Create",            &CefMessageRouterRendererSide::Create)
        .def("GetPendingCount",          &CefMessageRouterRendererSide::GetPendingCount)
        .def("OnContextCreated",         &CefMessageRouterRendererSide::OnContextCreated)
        .def("OnContextReleased",        &CefMessageRouterRendererSide::OnContextReleased)
        .def("OnProcessMessageReceived", &CefMessageRouterRendererSide::OnProcessMessageReceived);
}
