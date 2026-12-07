// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <pybind11/trampoline_self_life_support.h>

#include "include/wrapper/cef_resource_manager.h"

using Provider = CefResourceManager::Provider;
using Request  = CefResourceManager::Request;

// The manager deletes its providers on the IO thread, the Python side lives
// until then.
class ProviderPyToCpp : public Provider, public py::trampoline_self_life_support
{
public:
    bool
    OnRequest(scoped_refptr<Request> request) override
    {
        return CefPyCallOverride<bool>(
            static_cast<const Provider*>(this),
            "OnRequest",
            request)
            .value_or(false);
    }

    void
    OnRequestCanceled(scoped_refptr<Request> request) override
    {
        CefPyCallOverride(
            static_cast<const Provider*>(this),
            "OnRequestCanceled",
            request);
    }
};

void
BindCefResourceManager(py::module_& m)
{
    py::class_<CefResourceManager, CefRefPtr<CefResourceManager>> manager(
        m,
        "CefResourceManager");

    py::class_<Request, CefRefPtr<Request>>(manager, "Request")
        .def("url",                &Request::url)
        .def("browser",            &Request::browser)
        .def("frame",              &Request::frame)
        .def("request",            &Request::request)
        .def("url_filter",         &Request::url_filter)
        .def("mime_type_resolver", &Request::mime_type_resolver)
        .def("Continue",           &Request::Continue)
        .def("Stop",               &Request::Stop);

    py::class_<Provider, ProviderPyToCpp, py::smart_holder>(manager, "Provider")
        .def(py::init<>())
        .def("OnRequest",         &Provider::OnRequest)
        .def("OnRequestCanceled", &Provider::OnRequestCanceled);

    manager
        .def(py::init<>())
        .def("AddContentProvider",   &CefResourceManager::AddContentProvider)
        .def("AddDirectoryProvider", &CefResourceManager::AddDirectoryProvider)
        .def("AddArchiveProvider",   &CefResourceManager::AddArchiveProvider)
        .def(
            "AddProvider",
            [](CefResourceManager&       self,
               std::unique_ptr<Provider> provider,
               int                       order,
               const std::string&        identifier)
            {
                self.AddProvider(provider.release(), order, identifier);
            })
        .def("RemoveProviders",      &CefResourceManager::RemoveProviders)
        .def("RemoveAllProviders",   &CefResourceManager::RemoveAllProviders)
        .def("SetUrlFilter",         &CefResourceManager::SetUrlFilter)
        .def("SetMimeTypeResolver",  &CefResourceManager::SetMimeTypeResolver)
        .def("OnBeforeResourceLoad", &CefResourceManager::OnBeforeResourceLoad)
        .def("GetResourceHandler",   &CefResourceManager::GetResourceHandler);

    py::object str_type = py::module_::import("builtins").attr("str");

    manager.attr("UrlFilter") = py::module_::import("collections.abc")
        .attr("Callable")[py::make_tuple(
            py::list(py::make_tuple(str_type)),
            str_type)];
    manager.attr("MimeTypeResolver") = manager.attr("UrlFilter");
}
