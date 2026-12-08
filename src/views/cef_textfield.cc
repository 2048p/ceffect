// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/views/cef_textfield.h"

void
BindCefTextfield(py::module_& m)
{
    py::class_<CefTextfield, CefView, CefRefPtr<CefTextfield>>(m, "CefTextfield")
        .def_static("CreateTextfield", &CefTextfield::CreateTextfield)
        .def("SetPasswordInput",       &CefTextfield::SetPasswordInput)
        .def("IsPasswordInput",        &CefTextfield::IsPasswordInput)
        .def("SetReadOnly",            &CefTextfield::SetReadOnly)
        .def("IsReadOnly",             &CefTextfield::IsReadOnly)
        .def("GetText",                &CefTextfield::GetText)
        .def("SetText",                &CefTextfield::SetText)
        .def("AppendText",             &CefTextfield::AppendText)
        .def("InsertOrReplaceText",    &CefTextfield::InsertOrReplaceText)
        .def("HasSelection",           &CefTextfield::HasSelection)
        .def("GetSelectedText",        &CefTextfield::GetSelectedText)
        .def("SelectAll",              &CefTextfield::SelectAll)
        .def("ClearSelection",         &CefTextfield::ClearSelection)
        .def("GetSelectedRange",       &CefTextfield::GetSelectedRange)
        .def("SelectRange",            &CefTextfield::SelectRange)
        .def("GetCursorPosition",      &CefTextfield::GetCursorPosition)
        .def("SetFontList",            &CefTextfield::SetFontList)
        .def("ApplyTextColor",         &CefTextfield::ApplyTextColor)
        .def("ApplyTextStyle",         &CefTextfield::ApplyTextStyle)
        .def("IsCommandEnabled",       &CefTextfield::IsCommandEnabled)
        .def("ExecuteCommand",         &CefTextfield::ExecuteCommand)
        .def("ClearEditHistory",       &CefTextfield::ClearEditHistory)
        .def("SetPlaceholderText",     &CefTextfield::SetPlaceholderText)
        .def("GetPlaceholderText",     &CefTextfield::GetPlaceholderText)
        .def("SetAccessibleName",      &CefTextfield::SetAccessibleName);
}
