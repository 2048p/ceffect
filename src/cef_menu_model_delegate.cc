// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_menu_model.h"
#include "include/cef_menu_model_delegate.h"

class CefMenuModelDelegatePyToCpp : public CefPyToCppRefCounted<CefMenuModelDelegate>
{
public:
    void
    ExecuteCommand(CefRefPtr<CefMenuModel> menu_model,
                   int                     command_id,
                   cef_event_flags_t       event_flags) override
    {
        Override("ExecuteCommand", menu_model, command_id, event_flags);
    }

    void
    MouseOutsideMenu(CefRefPtr<CefMenuModel> menu_model,
                     const CefPoint&         screen_point) override
    {
        Override("MouseOutsideMenu", menu_model, screen_point);
    }

    void
    UnhandledOpenSubmenu(CefRefPtr<CefMenuModel> menu_model,
                         bool                    is_rtl) override
    {
        Override("UnhandledOpenSubmenu", menu_model, is_rtl);
    }

    void
    UnhandledCloseSubmenu(CefRefPtr<CefMenuModel> menu_model,
                          bool                    is_rtl) override
    {
        Override("UnhandledCloseSubmenu", menu_model, is_rtl);
    }

    void
    MenuWillShow(CefRefPtr<CefMenuModel> menu_model) override
    {
        Override("MenuWillShow", menu_model);
    }

    void
    MenuClosed(CefRefPtr<CefMenuModel> menu_model) override
    {
        Override("MenuClosed", menu_model);
    }

    bool
    FormatLabel(CefRefPtr<CefMenuModel> menu_model, CefString& label) override
    {
        return Override<bool>(
            "FormatLabel",
            menu_model,
            CefPyOut(label))
            .value_or(false);
    }
};

void
BindCefMenuModelDelegate(py::module_& m)
{
    py::class_<
        CefMenuModelDelegate,
        CefMenuModelDelegatePyToCpp,
        CefRefPtr<CefMenuModelDelegate>>(m, "CefMenuModelDelegate")
        .def(py::init<>())
        .def("ExecuteCommand",        &CefMenuModelDelegate::ExecuteCommand)
        .def("MouseOutsideMenu",      &CefMenuModelDelegate::MouseOutsideMenu)
        .def("UnhandledOpenSubmenu",  &CefMenuModelDelegate::UnhandledOpenSubmenu)
        .def("UnhandledCloseSubmenu", &CefMenuModelDelegate::UnhandledCloseSubmenu)
        .def("MenuWillShow",          &CefMenuModelDelegate::MenuWillShow)
        .def("MenuClosed",            &CefMenuModelDelegate::MenuClosed)
        .def("FormatLabel",           CefPyWrap(&CefMenuModelDelegate::FormatLabel));
}
