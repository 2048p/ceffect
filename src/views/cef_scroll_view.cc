// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_scroll_view.h"

void
BindCefScrollView(py::module_& m)
{
    py::class_<CefScrollView, CefView, CefRefPtr<CefScrollView>>(m, "CefScrollView")
        .def_static("CreateScrollView",      &CefScrollView::CreateScrollView)
        .def("SetContentView",               &CefScrollView::SetContentView)
        .def("GetContentView",               &CefScrollView::GetContentView)
        .def("GetVisibleContentRect",        &CefScrollView::GetVisibleContentRect)
        .def("HasHorizontalScrollbar",       &CefScrollView::HasHorizontalScrollbar)
        .def("GetHorizontalScrollbarHeight", &CefScrollView::GetHorizontalScrollbarHeight)
        .def("HasVerticalScrollbar",         &CefScrollView::HasVerticalScrollbar)
        .def("GetVerticalScrollbarWidth",    &CefScrollView::GetVerticalScrollbarWidth);
}
