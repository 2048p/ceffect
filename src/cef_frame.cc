// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_browser.h"
#include "include/cef_dom.h"
#include "include/cef_frame.h"
#include "include/cef_urlrequest.h"
#include "include/cef_v8.h"

void
BindCefFrame(py::module_& m)
{
    py::class_<CefFrame, CefRefPtr<CefFrame>>(m, "CefFrame")
        .def("IsValid",            &CefFrame::IsValid)
        .def("Undo",               &CefFrame::Undo)
        .def("Redo",               &CefFrame::Redo)
        .def("Cut",                &CefFrame::Cut)
        .def("Copy",               &CefFrame::Copy)
        .def("Paste",              &CefFrame::Paste)
        .def("PasteAndMatchStyle", &CefFrame::PasteAndMatchStyle)
        .def("Delete",             &CefFrame::Delete)
        .def("SelectAll",          &CefFrame::SelectAll)
        .def("ViewSource",         &CefFrame::ViewSource)
        .def("GetSource",          &CefFrame::GetSource)
        .def("GetText",            &CefFrame::GetText)
        .def("LoadRequest",        &CefFrame::LoadRequest)
        .def("LoadURL",            &CefFrame::LoadURL)
        .def("ExecuteJavaScript",  &CefFrame::ExecuteJavaScript)
        .def("IsMain",             &CefFrame::IsMain)
        .def("IsFocused",          &CefFrame::IsFocused)
        .def("GetName",            &CefFrame::GetName)
        .def("GetIdentifier",      &CefFrame::GetIdentifier)
        .def("GetParent",          &CefFrame::GetParent)
        .def("GetURL",             &CefFrame::GetURL)
        .def("GetBrowser",         &CefFrame::GetBrowser)
        .def("GetV8Context",       &CefFrame::GetV8Context)
        .def("VisitDOM",           &CefFrame::VisitDOM)
        .def("CreateURLRequest",   &CefFrame::CreateURLRequest)
        .def("SendProcessMessage", &CefFrame::SendProcessMessage);
}
