// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_navigation_entry.h"

void
BindCefNavigationEntry(py::module_& m)
{
    py::class_<
        CefNavigationEntry,
        CefRefPtr<CefNavigationEntry>> entry(m, "CefNavigationEntry");

    entry
        .def("IsValid",           &CefNavigationEntry::IsValid)
        .def("GetURL",            &CefNavigationEntry::GetURL)
        .def("GetDisplayURL",     &CefNavigationEntry::GetDisplayURL)
        .def("GetOriginalURL",    &CefNavigationEntry::GetOriginalURL)
        .def("GetTitle",          &CefNavigationEntry::GetTitle)
        .def("GetTransitionType", &CefNavigationEntry::GetTransitionType)
        .def("HasPostData",       &CefNavigationEntry::HasPostData)
        .def("GetCompletionTime", &CefNavigationEntry::GetCompletionTime)
        .def("GetHttpStatusCode", &CefNavigationEntry::GetHttpStatusCode)
        .def("GetSSLStatus",      &CefNavigationEntry::GetSSLStatus);

    entry.attr("TransitionType") = m.attr("cef_transition_type_t");
}
