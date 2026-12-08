// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "views/cef_button_delegate.h"

#include "include/views/cef_menu_button.h"
#include "include/views/cef_menu_button_delegate.h"

class CefMenuButtonDelegatePyToCpp : public CefButtonDelegatePyToCpp<CefMenuButtonDelegate>
{
public:
    void
    OnMenuButtonPressed(CefRefPtr<CefMenuButton>            menu_button,
                        const CefPoint&                     screen_point,
                        CefRefPtr<CefMenuButtonPressedLock> button_pressed_lock) override
    {
        Override("OnMenuButtonPressed", menu_button, screen_point, button_pressed_lock);
    }
};

void
BindCefMenuButtonDelegate(py::module_& m)
{
    py::class_<
        CefMenuButtonPressedLock,
        CefRefPtr<CefMenuButtonPressedLock>>(m, "CefMenuButtonPressedLock");

    py::class_<
        CefMenuButtonDelegate,
        CefMenuButtonDelegatePyToCpp,
        CefButtonDelegate,
        CefRefPtr<CefMenuButtonDelegate>>(
        m, "CefMenuButtonDelegate")
        .def(py::init<>())
        .def("OnMenuButtonPressed", &CefMenuButtonDelegate::OnMenuButtonPressed);
}
