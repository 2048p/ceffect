// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_scheme.h"

class CefSchemeHandlerFactoryPyToCpp : public CefPyToCppRefCounted<CefSchemeHandlerFactory>
{
public:
    CefRefPtr<CefResourceHandler>
    Create(CefRefPtr<CefBrowser> browser,
           CefRefPtr<CefFrame>   frame,
           const CefString&      scheme_name,
           CefRefPtr<CefRequest> request) override
    {
        return Override<CefRefPtr<CefResourceHandler>>(
            "Create",
            browser,
            frame,
            scheme_name,
            request)
            .value_or(nullptr);
    }
};

void
BindCefScheme(py::module_& m)
{
    // Lent for the call, like a CefRawPtr.
    py::class_<
        CefSchemeRegistrar,
        std::unique_ptr<CefSchemeRegistrar, py::nodelete>>(
        m, "CefSchemeRegistrar")
        .def("AddCustomScheme", &CefSchemeRegistrar::AddCustomScheme);

    py::class_<
        CefSchemeHandlerFactory,
        CefSchemeHandlerFactoryPyToCpp,
        CefRefPtr<CefSchemeHandlerFactory>>(m, "CefSchemeHandlerFactory")
        .def(py::init<>())
        .def("Create", &CefSchemeHandlerFactory::Create);

    m.def("CefRegisterSchemeHandlerFactory", &CefRegisterSchemeHandlerFactory);
    m.def("CefClearSchemeHandlerFactories",  &CefClearSchemeHandlerFactories);
}
