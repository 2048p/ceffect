// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_command_handler.h"

class CefCommandHandlerPyToCpp : public CefPyToCppRefCounted<CefCommandHandler>
{
public:
    bool
    OnChromeCommand(CefRefPtr<CefBrowser>         browser,
                    int                           command_id,
                    cef_window_open_disposition_t disposition) override
    {
        return Override<bool>(
            "OnChromeCommand",
            browser,
            command_id,
            disposition)
            .value_or(false);
    }

    bool
    IsChromeAppMenuItemVisible(CefRefPtr<CefBrowser> browser,
                               int                   command_id) override
    {
        return Override<bool>(
            "IsChromeAppMenuItemVisible",
            browser,
            command_id)
            .value_or(true);
    }

    bool
    IsChromeAppMenuItemEnabled(CefRefPtr<CefBrowser> browser,
                               int                   command_id) override
    {
        return Override<bool>(
            "IsChromeAppMenuItemEnabled",
            browser,
            command_id)
            .value_or(true);
    }

    bool
    IsChromePageActionIconVisible(cef_chrome_page_action_icon_type_t icon_type) override
    {
        return Override<bool>(
            "IsChromePageActionIconVisible",
            icon_type)
            .value_or(true);
    }

    bool
    IsChromeToolbarButtonVisible(cef_chrome_toolbar_button_type_t button_type) override
    {
        return Override<bool>(
            "IsChromeToolbarButtonVisible",
            button_type)
            .value_or(true);
    }
};

void
BindCefCommandHandler(py::module_& m)
{
    py::class_<
        CefCommandHandler,
        CefCommandHandlerPyToCpp,
        CefRefPtr<CefCommandHandler>>(m, "CefCommandHandler")
        .def(py::init<>())
        .def("OnChromeCommand",               &CefCommandHandler::OnChromeCommand)
        .def("IsChromeAppMenuItemVisible",    &CefCommandHandler::IsChromeAppMenuItemVisible)
        .def("IsChromeAppMenuItemEnabled",    &CefCommandHandler::IsChromeAppMenuItemEnabled)
        .def("IsChromePageActionIconVisible", &CefCommandHandler::IsChromePageActionIconVisible)
        .def("IsChromeToolbarButtonVisible",  &CefCommandHandler::IsChromeToolbarButtonVisible);
}
