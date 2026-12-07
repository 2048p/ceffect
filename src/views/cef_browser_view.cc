// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/views/cef_browser_view.h"

void
BindCefBrowserView(py::module_& m)
{
    py::class_<
        CefBrowserView,
        CefView,
        CefRefPtr<CefBrowserView>>(m, "CefBrowserView")
        .def_static("CreateBrowserView", &CefBrowserView::CreateBrowserView)
        .def_static("GetForBrowser",     &CefBrowserView::GetForBrowser)
        .def("GetBrowser",               &CefBrowserView::GetBrowser)
        .def("GetChromeToolbar",         &CefBrowserView::GetChromeToolbar)
        .def("SetPreferAccelerators",    &CefBrowserView::SetPreferAccelerators)
        .def("GetRuntimeStyle",          &CefBrowserView::GetRuntimeStyle);
}
