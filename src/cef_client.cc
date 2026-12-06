// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_client.h"

class PyCefClient : public PyRefCounted<CefClient>
{
public:
    CefRefPtr<CefDisplayHandler>
    GetDisplayHandler() override
    {
        return Override<CefRefPtr<CefDisplayHandler>>("GetDisplayHandler").value_or(CefClient::GetDisplayHandler());
    }

    CefRefPtr<CefLifeSpanHandler>
    GetLifeSpanHandler() override
    {
        return Override<CefRefPtr<CefLifeSpanHandler>>("GetLifeSpanHandler").value_or(CefClient::GetLifeSpanHandler());
    }

    CefRefPtr<CefLoadHandler>
    GetLoadHandler() override
    {
        return Override<CefRefPtr<CefLoadHandler>>("GetLoadHandler").value_or(CefClient::GetLoadHandler());
    }
};

void
BindCefClient(py::module_& m)
{
    py::class_<CefClient, PyCefClient, CefRefPtr<CefClient>>(m, "CefClient")
        .def(py::init<>())
        .def("GetDisplayHandler",  &CefClient::GetDisplayHandler)
        .def("GetLifeSpanHandler", &CefClient::GetLifeSpanHandler)
        .def("GetLoadHandler",     &CefClient::GetLoadHandler);
}
