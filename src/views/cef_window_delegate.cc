// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "views/cef_view_delegate.h"

#include "include/views/cef_window.h"
#include "include/views/cef_window_delegate.h"

class CefWindowDelegatePyToCpp : public CefViewDelegatePyToCpp<CefWindowDelegate>
{
public:
    void
    OnWindowCreated(CefRefPtr<CefWindow> window) override
    {
        Override("OnWindowCreated", window);
    }

    void
    OnWindowClosing(CefRefPtr<CefWindow> window) override
    {
        Override("OnWindowClosing", window);
    }

    void
    OnWindowDestroyed(CefRefPtr<CefWindow> window) override
    {
        Override("OnWindowDestroyed", window);
    }

    void
    OnWindowActivationChanged(CefRefPtr<CefWindow> window, bool active) override
    {
        Override("OnWindowActivationChanged", window, active);
    }

    void
    OnWindowBoundsChanged(CefRefPtr<CefWindow> window,
                          const CefRect&       new_bounds) override
    {
        Override("OnWindowBoundsChanged", window, new_bounds);
    }

    void
    OnWindowFullscreenTransition(CefRefPtr<CefWindow> window,
                                 bool                 is_completed) override
    {
        Override("OnWindowFullscreenTransition", window, is_completed);
    }

    bool
    IsWindowModalDialog(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>("IsWindowModalDialog", window).value_or(false);
    }

    CefRect
    GetInitialBounds(CefRefPtr<CefWindow> window) override
    {
        return Override<CefRect>(
            "GetInitialBounds",
            window)
            .value_or(CefRect());
    }

    cef_show_state_t
    GetInitialShowState(CefRefPtr<CefWindow> window) override
    {
        return Override<cef_show_state_t>(
            "GetInitialShowState",
            window)
            .value_or(CEF_SHOW_STATE_NORMAL);
    }

    bool
    IsFrameless(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>("IsFrameless", window).value_or(false);
    }

    bool
    WithStandardWindowButtons(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>(
            "WithStandardWindowButtons",
            window)
            .value_or(CefWindowDelegate::WithStandardWindowButtons(window));
    }

    cef_state_t
    AcceptsFirstMouse(CefRefPtr<CefWindow> window) override
    {
        return Override<cef_state_t>(
            "AcceptsFirstMouse",
            window)
            .value_or(STATE_DEFAULT);
    }

    bool
    CanResize(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>("CanResize", window).value_or(true);
    }

    bool
    CanMaximize(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>("CanMaximize", window).value_or(true);
    }

    bool
    CanMinimize(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>("CanMinimize", window).value_or(true);
    }

    bool
    CanClose(CefRefPtr<CefWindow> window) override
    {
        return Override<bool>("CanClose", window).value_or(true);
    }

    bool
    OnAccelerator(CefRefPtr<CefWindow> window, int command_id) override
    {
        return Override<bool>(
            "OnAccelerator",
            window,
            command_id)
            .value_or(false);
    }

    bool
    OnKeyEvent(CefRefPtr<CefWindow> window, const CefKeyEvent& event) override
    {
        return Override<bool>("OnKeyEvent", window, event).value_or(false);
    }

    void
    OnThemeColorsChanged(CefRefPtr<CefWindow> window,
                         bool                 chrome_theme) override
    {
        Override("OnThemeColorsChanged", window, chrome_theme);
    }

    cef_runtime_style_t
    GetWindowRuntimeStyle() override
    {
        return Override<cef_runtime_style_t>("GetWindowRuntimeStyle")
            .value_or(CEF_RUNTIME_STYLE_DEFAULT);
    }
};

void
BindCefWindowDelegate(py::module_& m)
{
    py::class_<
        CefWindowDelegate,
        CefWindowDelegatePyToCpp,
        CefPanelDelegate,
        CefRefPtr<CefWindowDelegate>>(
        m, "CefWindowDelegate")
        .def(py::init<>())
        .def("OnWindowCreated",              &CefWindowDelegate::OnWindowCreated)
        .def("OnWindowClosing",              &CefWindowDelegate::OnWindowClosing)
        .def("OnWindowDestroyed",            &CefWindowDelegate::OnWindowDestroyed)
        .def("OnWindowActivationChanged",    &CefWindowDelegate::OnWindowActivationChanged)
        .def("OnWindowBoundsChanged",        &CefWindowDelegate::OnWindowBoundsChanged)
        .def("OnWindowFullscreenTransition", &CefWindowDelegate::OnWindowFullscreenTransition)
        .def("IsWindowModalDialog",          &CefWindowDelegate::IsWindowModalDialog)
        .def("GetInitialBounds",             &CefWindowDelegate::GetInitialBounds)
        .def("GetInitialShowState",          &CefWindowDelegate::GetInitialShowState)
        .def("IsFrameless",                  &CefWindowDelegate::IsFrameless)
        .def("WithStandardWindowButtons",    &CefWindowDelegate::WithStandardWindowButtons)
        .def("AcceptsFirstMouse",            &CefWindowDelegate::AcceptsFirstMouse)
        .def("CanResize",                    &CefWindowDelegate::CanResize)
        .def("CanMaximize",                  &CefWindowDelegate::CanMaximize)
        .def("CanMinimize",                  &CefWindowDelegate::CanMinimize)
        .def("CanClose",                     &CefWindowDelegate::CanClose)
        .def("OnAccelerator",                &CefWindowDelegate::OnAccelerator)
        .def("OnKeyEvent",                   &CefWindowDelegate::OnKeyEvent)
        .def("OnThemeColorsChanged",         &CefWindowDelegate::OnThemeColorsChanged)
        .def("GetWindowRuntimeStyle",        &CefWindowDelegate::GetWindowRuntimeStyle);
}
