// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_focus_handler.h"

class CefFocusHandlerPyToCpp : public CefPyToCppRefCounted<CefFocusHandler>
{
public:
    void
    OnTakeFocus(CefRefPtr<CefBrowser> browser, bool next) override
    {
        Override("OnTakeFocus", browser, next);
    }

    bool
    OnSetFocus(CefRefPtr<CefBrowser> browser, FocusSource source) override
    {
        return Override<bool>("OnSetFocus", browser, source).value_or(false);
    }

    void
    OnGotFocus(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnGotFocus", browser);
    }
};

void
BindCefFocusHandler(py::module_& m)
{
    py::class_<
        CefFocusHandler,
        CefFocusHandlerPyToCpp,
        CefRefPtr<CefFocusHandler>> handler(m, "CefFocusHandler");

    handler
        .def(py::init<>())
        .def("OnTakeFocus", &CefFocusHandler::OnTakeFocus)
        .def("OnSetFocus",  &CefFocusHandler::OnSetFocus)
        .def("OnGotFocus",  &CefFocusHandler::OnGotFocus);

    handler.attr("FocusSource") = m.attr("cef_focus_source_t");
}
