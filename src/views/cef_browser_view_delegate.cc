// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "views/cef_view_delegate.h"

#include "include/views/cef_browser_view.h"
#include "include/views/cef_browser_view_delegate.h"

class CefBrowserViewDelegatePyToCpp : public CefViewDelegatePyToCpp<CefBrowserViewDelegate>
{
public:
    void
    OnBrowserCreated(CefRefPtr<CefBrowserView> browser_view,
                     CefRefPtr<CefBrowser>     browser) override
    {
        Override("OnBrowserCreated", browser_view, browser);
    }

    void
    OnBrowserDestroyed(CefRefPtr<CefBrowserView> browser_view,
                       CefRefPtr<CefBrowser>     browser) override
    {
        Override("OnBrowserDestroyed", browser_view, browser);
    }

    CefRefPtr<CefBrowserViewDelegate>
    GetDelegateForPopupBrowserView(CefRefPtr<CefBrowserView> browser_view,
                                   const CefBrowserSettings& settings,
                                   CefRefPtr<CefClient>      client,
                                   bool                      is_devtools) override
    {
        return Override<CefRefPtr<CefBrowserViewDelegate>>(
            "GetDelegateForPopupBrowserView",
            browser_view,
            settings,
            client,
            is_devtools)
            .value_or(this);
    }

    bool
    OnPopupBrowserViewCreated(CefRefPtr<CefBrowserView> browser_view,
                              CefRefPtr<CefBrowserView> popup_browser_view,
                              bool                      is_devtools) override
    {
        return Override<bool>(
            "OnPopupBrowserViewCreated",
            browser_view,
            popup_browser_view,
            is_devtools)
            .value_or(false);
    }

    ChromeToolbarType
    GetChromeToolbarType(CefRefPtr<CefBrowserView> browser_view) override
    {
        return Override<ChromeToolbarType>(
            "GetChromeToolbarType",
            browser_view)
            .value_or(CEF_CTT_NONE);
    }

    bool
    UseFramelessWindowForPictureInPicture(CefRefPtr<CefBrowserView> browser_view) override
    {
        return Override<bool>(
            "UseFramelessWindowForPictureInPicture",
            browser_view)
            .value_or(false);
    }

    bool
    AllowMoveForPictureInPicture(CefRefPtr<CefBrowserView> browser_view) override
    {
        return Override<bool>(
            "AllowMoveForPictureInPicture",
            browser_view)
            .value_or(false);
    }

    bool
    AllowPictureInPictureWithoutUserActivation(CefRefPtr<CefBrowserView> browser_view) override
    {
        return Override<bool>(
            "AllowPictureInPictureWithoutUserActivation",
            browser_view)
            .value_or(false);
    }

    bool
    OnGestureCommand(CefRefPtr<CefBrowserView> browser_view,
                     cef_gesture_command_t     gesture_command) override
    {
        return Override<bool>(
            "OnGestureCommand",
            browser_view,
            gesture_command)
            .value_or(false);
    }

    cef_runtime_style_t
    GetBrowserRuntimeStyle() override
    {
        return Override<cef_runtime_style_t>("GetBrowserRuntimeStyle")
            .value_or(CEF_RUNTIME_STYLE_DEFAULT);
    }
};

void
BindCefBrowserViewDelegate(py::module_& m)
{
    py::class_<
        CefBrowserViewDelegate,
        CefBrowserViewDelegatePyToCpp,
        CefViewDelegate,
        CefRefPtr<CefBrowserViewDelegate>>
        delegate(m, "CefBrowserViewDelegate");

    delegate
        .def(py::init<>())
        .def("OnBrowserCreated",                           &CefBrowserViewDelegate::OnBrowserCreated)
        .def("OnBrowserDestroyed",                         &CefBrowserViewDelegate::OnBrowserDestroyed)
        .def("GetDelegateForPopupBrowserView",             &CefBrowserViewDelegate::GetDelegateForPopupBrowserView)
        .def("OnPopupBrowserViewCreated",                  &CefBrowserViewDelegate::OnPopupBrowserViewCreated)
        .def("GetChromeToolbarType",                       &CefBrowserViewDelegate::GetChromeToolbarType)
        .def("UseFramelessWindowForPictureInPicture",      &CefBrowserViewDelegate::UseFramelessWindowForPictureInPicture)
        .def("AllowMoveForPictureInPicture",               &CefBrowserViewDelegate::AllowMoveForPictureInPicture)
        .def("AllowPictureInPictureWithoutUserActivation", &CefBrowserViewDelegate::AllowPictureInPictureWithoutUserActivation)
        .def("OnGestureCommand",                           &CefBrowserViewDelegate::OnGestureCommand)
        .def("GetBrowserRuntimeStyle",                     &CefBrowserViewDelegate::GetBrowserRuntimeStyle);

    delegate.attr("ChromeToolbarType") = m.attr("cef_chrome_toolbar_type_t");
}
