// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_message_router.h"

using BrowserSide  = CefMessageRouterBrowserSide;
using RendererSide = CefMessageRouterRendererSide;
using Callback     = BrowserSide::Callback;
using Handler      = BrowserSide::Handler;

class HandlerPyToCpp : public Handler
{
public:
    bool
    OnQuery(CefRefPtr<CefBrowser> browser,
            CefRefPtr<CefFrame>   frame,
            int64_t               query_id,
            const CefString&      request,
            bool                  persistent,
            CefRefPtr<Callback>   callback) override
    {
        return CefPyCallOverride<bool>(
            static_cast<const Handler*>(this),
            "OnQuery",
            browser,
            frame,
            query_id,
            request,
            persistent,
            callback)
            .value_or(false);
    }

    // Python gets the buffer as a CefBinaryBuffer, it only reads it.
    bool
    OnQuery(CefRefPtr<CefBrowser>            browser,
            CefRefPtr<CefFrame>              frame,
            int64_t                          query_id,
            CefRefPtr<const CefBinaryBuffer> request,
            bool                             persistent,
            CefRefPtr<Callback>              callback) override
    {
        return CefPyCallOverride<bool>(
            static_cast<const Handler*>(this),
            "OnQuery",
            browser,
            frame,
            query_id,
            CefRefPtr<CefBinaryBuffer>(const_cast<CefBinaryBuffer*>(request.get())),
            persistent,
            callback)
            .value_or(false);
    }

    void
    OnQueryCanceled(CefRefPtr<CefBrowser> browser,
                    CefRefPtr<CefFrame>   frame,
                    int64_t               query_id) override
    {
        CefPyCallOverride(
            static_cast<const Handler*>(this),
            "OnQueryCanceled",
            browser,
            frame,
            query_id);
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

    py::class_<
        CefBinaryBuffer,
        CefRefPtr<CefBinaryBuffer>>(m, "CefBinaryBuffer", py::buffer_protocol())
        .def_buffer([](CefBinaryBuffer& self)
        {
            return py::buffer_info(
                self.GetData(),
                1,
                "B",
                static_cast<py::ssize_t>(self.GetSize()),
                true);
        })
        .def("GetData", [](py::object self) { return py::memoryview(self); })
        .def("GetSize", &CefBinaryBuffer::GetSize);

    py::class_<BrowserSide, CefRefPtr<BrowserSide>> browser_side(
        m,
        "CefMessageRouterBrowserSide");

    py::class_<Callback, CefRefPtr<Callback>>(browser_side, "Callback")
        .def("Success", py::overload_cast<const CefString&>(&Callback::Success))
        .def(
            "Success",
            CefPyWrap(py::overload_cast<const void*, size_t>(&Callback::Success)))
        .def("Failure", &Callback::Failure);

    py::class_<Handler, HandlerPyToCpp> handler(browser_side, "Handler");

    handler
        .def(py::init<>())
        .def(
            "OnQuery",
            py::overload_cast<
                CefRefPtr<CefBrowser>,
                CefRefPtr<CefFrame>,
                int64_t,
                const CefString&,
                bool,
                CefRefPtr<Callback>>(&Handler::OnQuery))
        .def(
            "OnQuery",
            [](Handler&                   self,
               CefRefPtr<CefBrowser>      browser,
               CefRefPtr<CefFrame>        frame,
               int64_t                    query_id,
               CefRefPtr<CefBinaryBuffer> request,
               bool                       persistent,
               CefRefPtr<Callback>        callback)
            {
                return self.OnQuery(
                    browser,
                    frame,
                    query_id,
                    request,
                    persistent,
                    callback);
            })
        .def("OnQueryCanceled", &Handler::OnQueryCanceled);

    handler.attr("Callback") = browser_side.attr("Callback");

    // Handlers have to outlive the router, like in C++.
    browser_side
        .def_static("Create",             &BrowserSide::Create)
        .def("AddHandler",                &BrowserSide::AddHandler, py::keep_alive<1, 2>())
        .def("RemoveHandler",             &BrowserSide::RemoveHandler)
        .def("CancelPending",             &BrowserSide::CancelPending)
        .def("GetPendingCount",           &BrowserSide::GetPendingCount)
        .def("OnBeforeClose",             &BrowserSide::OnBeforeClose)
        .def("OnRenderProcessTerminated", &BrowserSide::OnRenderProcessTerminated)
        .def("OnBeforeBrowse",            &BrowserSide::OnBeforeBrowse)
        .def("OnProcessMessageReceived",  &BrowserSide::OnProcessMessageReceived);

    py::class_<RendererSide, CefRefPtr<RendererSide>>(m, "CefMessageRouterRendererSide")
        .def_static("Create",            &RendererSide::Create)
        .def("GetPendingCount",          &RendererSide::GetPendingCount)
        .def("OnContextCreated",         &RendererSide::OnContextCreated)
        .def("OnContextReleased",        &RendererSide::OnContextReleased)
        .def("OnProcessMessageReceived", &RendererSide::OnProcessMessageReceived);
}
