// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/views/cef_browser_view.h"
#include "include/views/cef_panel.h"
#include "include/views/cef_view.h"
#include "include/views/cef_window.h"

void
BindCefView(py::module_& m)
{
    py::class_<CefView, CefRefPtr<CefView>>(m, "CefView")
        .def("AsBrowserView",            &CefView::AsBrowserView)
        .def("AsPanel",                  &CefView::AsPanel)
        .def("GetTypeString",            &CefView::GetTypeString)
        .def("ToString",                 &CefView::ToString)
        .def("IsValid",                  &CefView::IsValid)
        .def("IsAttached",               &CefView::IsAttached)
        .def("IsSame",                   &CefView::IsSame)
        .def("GetDelegate",              &CefView::GetDelegate)
        .def("GetWindow",                &CefView::GetWindow)
        .def("GetID",                    &CefView::GetID)
        .def("SetID",                    &CefView::SetID)
        .def("GetGroupID",               &CefView::GetGroupID)
        .def("SetGroupID",               &CefView::SetGroupID)
        .def("GetParentView",            &CefView::GetParentView)
        .def("GetViewForID",             &CefView::GetViewForID)
        .def("SetBounds",                &CefView::SetBounds)
        .def("GetBounds",                &CefView::GetBounds)
        .def("GetBoundsInScreen",        &CefView::GetBoundsInScreen)
        .def("SetSize",                  &CefView::SetSize)
        .def("GetSize",                  &CefView::GetSize)
        .def("SetPosition",              &CefView::SetPosition)
        .def("GetPosition",              &CefView::GetPosition)
        .def("SetInsets",                &CefView::SetInsets)
        .def("GetInsets",                &CefView::GetInsets)
        .def("GetPreferredSize",         &CefView::GetPreferredSize)
        .def("SizeToPreferredSize",      &CefView::SizeToPreferredSize)
        .def("GetMinimumSize",           &CefView::GetMinimumSize)
        .def("GetMaximumSize",           &CefView::GetMaximumSize)
        .def("GetHeightForWidth",        &CefView::GetHeightForWidth)
        .def("InvalidateLayout",         &CefView::InvalidateLayout)
        .def("SetVisible",               &CefView::SetVisible)
        .def("IsVisible",                &CefView::IsVisible)
        .def("IsDrawn",                  &CefView::IsDrawn)
        .def("SetEnabled",               &CefView::SetEnabled)
        .def("IsEnabled",                &CefView::IsEnabled)
        .def("SetFocusable",             &CefView::SetFocusable)
        .def("IsFocusable",              &CefView::IsFocusable)
        .def("IsAccessibilityFocusable", &CefView::IsAccessibilityFocusable)
        .def("HasFocus",                 &CefView::HasFocus)
        .def("RequestFocus",             &CefView::RequestFocus)
        .def("SetBackgroundColor",       &CefView::SetBackgroundColor)
        .def("GetBackgroundColor",       &CefView::GetBackgroundColor)
        .def("GetThemeColor",            &CefView::GetThemeColor)
        .def("ConvertPointToScreen",     &CefView::ConvertPointToScreen)
        .def("ConvertPointFromScreen",   &CefView::ConvertPointFromScreen)
        .def("ConvertPointToWindow",     &CefView::ConvertPointToWindow)
        .def("ConvertPointFromWindow",   &CefView::ConvertPointFromWindow)
        .def("ConvertPointToView",       &CefView::ConvertPointToView)
        .def("ConvertPointFromView",     &CefView::ConvertPointFromView);
}
