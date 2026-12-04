// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_values.h"

void
BindCefValues(py::module_& m)
{
    py::class_<CefValue, CefRefPtr<CefValue>>(m, "CefValue")
        .def_static("Create", &CefValue::Create)
        .def("IsValid",       &CefValue::IsValid)
        .def("IsOwned",       &CefValue::IsOwned)
        .def("IsReadOnly",    &CefValue::IsReadOnly)
        .def("IsSame",        &CefValue::IsSame)
        .def("IsEqual",       &CefValue::IsEqual)
        .def("Copy",          &CefValue::Copy)
        .def("GetType",       &CefValue::GetType)
        .def("GetBool",       &CefValue::GetBool)
        .def("GetInt",        &CefValue::GetInt)
        .def("GetDouble",     &CefValue::GetDouble)
        .def("GetString",     &CefValue::GetString)
        .def("GetBinary",     &CefValue::GetBinary)
        .def("GetDictionary", &CefValue::GetDictionary)
        .def("GetList",       &CefValue::GetList)
        .def("SetNull",       &CefValue::SetNull)
        .def("SetBool",       &CefValue::SetBool)
        .def("SetInt",        &CefValue::SetInt)
        .def("SetDouble",     &CefValue::SetDouble)
        .def("SetString",     &CefValue::SetString)
        .def("SetBinary",     &CefValue::SetBinary)
        .def("SetDictionary", &CefValue::SetDictionary)
        .def("SetList",       &CefValue::SetList);

}
