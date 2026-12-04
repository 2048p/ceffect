// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/views/cef_browser_view.h"
#include "include/views/cef_display.h"
#include "include/views/cef_window.h"

void
BindCefWindow(py::module_& m)
{
    py::class_<CefWindow, CefPanel, CefRefPtr<CefWindow>>(m, "CefWindow")
        .def_static("CreateTopLevelWindow", &CefWindow::CreateTopLevelWindow)
        .def("Show",                        &CefWindow::Show)
        .def("ShowAsBrowserModalDialog",    &CefWindow::ShowAsBrowserModalDialog)
        .def("Hide",                        &CefWindow::Hide)
        .def("CenterWindow",                &CefWindow::CenterWindow)
        .def("Close",                       &CefWindow::Close)
        .def("IsClosed",                    &CefWindow::IsClosed)
        .def("Activate",                    &CefWindow::Activate)
        .def("Deactivate",                  &CefWindow::Deactivate)
        .def("IsActive",                    &CefWindow::IsActive)
        .def("BringToTop",                  &CefWindow::BringToTop)
        .def("SetAlwaysOnTop",              &CefWindow::SetAlwaysOnTop)
        .def("IsAlwaysOnTop",               &CefWindow::IsAlwaysOnTop)
        .def("Maximize",                    &CefWindow::Maximize)
        .def("Minimize",                    &CefWindow::Minimize)
        .def("Restore",                     &CefWindow::Restore)
        .def("SetFullscreen",               &CefWindow::SetFullscreen)
        .def("IsMaximized",                 &CefWindow::IsMaximized)
        .def("IsMinimized",                 &CefWindow::IsMinimized)
        .def("IsFullscreen",                &CefWindow::IsFullscreen)
        .def("GetFocusedView",              &CefWindow::GetFocusedView)
        .def("SetTitle",                    &CefWindow::SetTitle)
        .def("GetTitle",                    &CefWindow::GetTitle)
        .def("SetWindowIcon",               &CefWindow::SetWindowIcon)
        .def("GetWindowIcon",               &CefWindow::GetWindowIcon)
        .def("SetWindowAppIcon",            &CefWindow::SetWindowAppIcon)
        .def("GetWindowAppIcon",            &CefWindow::GetWindowAppIcon)
        .def("ShowMenu",                    &CefWindow::ShowMenu)
        .def("CancelMenu",                  &CefWindow::CancelMenu)
        .def("GetDisplay",                  &CefWindow::GetDisplay)
        .def("GetClientAreaBoundsInScreen", &CefWindow::GetClientAreaBoundsInScreen)
        .def("SetDraggableRegions",         &CefWindow::SetDraggableRegions)
        .def("GetWindowHandle",             &CefWindow::GetWindowHandle)
        .def("SendKeyPress",                &CefWindow::SendKeyPress)
        .def("SendMouseMove",               &CefWindow::SendMouseMove)
        .def("SetAccelerator",              &CefWindow::SetAccelerator)
        .def("RemoveAccelerator",           &CefWindow::RemoveAccelerator)
        .def("RemoveAllAccelerators",       &CefWindow::RemoveAllAccelerators)
        .def("SetThemeColor",               &CefWindow::SetThemeColor)
        .def("ThemeChanged",                &CefWindow::ThemeChanged)
        .def("GetRuntimeStyle",             &CefWindow::GetRuntimeStyle);
}
