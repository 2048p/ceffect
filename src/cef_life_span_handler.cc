// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_life_span_handler.h"

class CefLifeSpanHandlerPyToCpp : public CefPyToCppRefCounted<CefLifeSpanHandler>
{
public:
    void
    OnBeforePopupAborted(CefRefPtr<CefBrowser> browser, int popup_id) override
    {
        Override("OnBeforePopupAborted", browser, popup_id);
    }

    void
    OnAfterCreated(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnAfterCreated", browser);
    }

    bool
    DoClose(CefRefPtr<CefBrowser> browser) override
    {
        return Override<bool>("DoClose", browser).value_or(false);
    }

    void
    OnBeforeClose(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnBeforeClose", browser);
    }
};

void
BindCefLifeSpanHandler(py::module_& m)
{
    py::class_<CefLifeSpanHandler, CefLifeSpanHandlerPyToCpp, CefRefPtr<CefLifeSpanHandler>>(m, "CefLifeSpanHandler")
        .def(py::init<>())
        .def("OnBeforePopupAborted", &CefLifeSpanHandler::OnBeforePopupAborted)
        .def("OnAfterCreated",       &CefLifeSpanHandler::OnAfterCreated)
        .def("DoClose",              &CefLifeSpanHandler::DoClose)
        .def("OnBeforeClose",        &CefLifeSpanHandler::OnBeforeClose);
}
