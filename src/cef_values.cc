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

    py::class_<
        CefBinaryValue,
        CefRefPtr<CefBinaryValue>>(m, "CefBinaryValue", py::buffer_protocol())
        .def_buffer([](CefBinaryValue& self)
        {
            return py::buffer_info(
                const_cast<void*>(self.GetRawData()),
                1,
                "B",
                static_cast<py::ssize_t>(self.GetSize()),
                true);
        })
        .def_static("Create", CefPyWrap(&CefBinaryValue::Create))
        .def("IsValid",       &CefBinaryValue::IsValid)
        .def("IsOwned",       &CefBinaryValue::IsOwned)
        .def("IsSame",        &CefBinaryValue::IsSame)
        .def("IsEqual",       &CefBinaryValue::IsEqual)
        .def("Copy",          &CefBinaryValue::Copy)
        .def("GetRawData",    [](py::object self) { return py::memoryview(self); })
        .def("GetSize",       &CefBinaryValue::GetSize)
        .def("GetData",       CefPyWrap(&CefBinaryValue::GetData));

    py::class_<
        CefDictionaryValue,
        CefRefPtr<CefDictionaryValue>> dictionary(m, "CefDictionaryValue");

    dictionary
        .def_static("Create", &CefDictionaryValue::Create)
        .def("IsValid",       &CefDictionaryValue::IsValid)
        .def("IsOwned",       &CefDictionaryValue::IsOwned)
        .def("IsReadOnly",    &CefDictionaryValue::IsReadOnly)
        .def("IsSame",        &CefDictionaryValue::IsSame)
        .def("IsEqual",       &CefDictionaryValue::IsEqual)
        .def("Copy",          &CefDictionaryValue::Copy)
        .def("GetSize",       &CefDictionaryValue::GetSize)
        .def("Clear",         &CefDictionaryValue::Clear)
        .def("HasKey",        &CefDictionaryValue::HasKey)
        .def("GetKeys",       CefPyWrap(&CefDictionaryValue::GetKeys))
        .def("Remove",        &CefDictionaryValue::Remove)
        .def("GetType",       &CefDictionaryValue::GetType)
        .def("GetValue",      &CefDictionaryValue::GetValue)
        .def("GetBool",       &CefDictionaryValue::GetBool)
        .def("GetInt",        &CefDictionaryValue::GetInt)
        .def("GetDouble",     &CefDictionaryValue::GetDouble)
        .def("GetString",     &CefDictionaryValue::GetString)
        .def("GetBinary",     &CefDictionaryValue::GetBinary)
        .def("GetDictionary", &CefDictionaryValue::GetDictionary)
        .def("GetList",       &CefDictionaryValue::GetList)
        .def("SetValue",      &CefDictionaryValue::SetValue)
        .def("SetNull",       &CefDictionaryValue::SetNull)
        .def("SetBool",       &CefDictionaryValue::SetBool)
        .def("SetInt",        &CefDictionaryValue::SetInt)
        .def("SetDouble",     &CefDictionaryValue::SetDouble)
        .def("SetString",     &CefDictionaryValue::SetString)
        .def("SetBinary",     &CefDictionaryValue::SetBinary)
        .def("SetDictionary", &CefDictionaryValue::SetDictionary)
        .def("SetList",       &CefDictionaryValue::SetList);

    py::module_ builtins = py::module_::import("builtins");

    dictionary.attr("KeyList") = builtins.attr("list")[builtins.attr("str")];

    py::class_<CefListValue, CefRefPtr<CefListValue>>(m, "CefListValue")
        .def_static("Create", &CefListValue::Create)
        .def("IsValid",       &CefListValue::IsValid)
        .def("IsOwned",       &CefListValue::IsOwned)
        .def("IsReadOnly",    &CefListValue::IsReadOnly)
        .def("IsSame",        &CefListValue::IsSame)
        .def("IsEqual",       &CefListValue::IsEqual)
        .def("Copy",          &CefListValue::Copy)
        .def("SetSize",       &CefListValue::SetSize)
        .def("GetSize",       &CefListValue::GetSize)
        .def("Clear",         &CefListValue::Clear)
        .def("Remove",        &CefListValue::Remove)
        .def("GetType",       &CefListValue::GetType)
        .def("GetValue",      &CefListValue::GetValue)
        .def("GetBool",       &CefListValue::GetBool)
        .def("GetInt",        &CefListValue::GetInt)
        .def("GetDouble",     &CefListValue::GetDouble)
        .def("GetString",     &CefListValue::GetString)
        .def("GetBinary",     &CefListValue::GetBinary)
        .def("GetDictionary", &CefListValue::GetDictionary)
        .def("GetList",       &CefListValue::GetList)
        .def("SetValue",      &CefListValue::SetValue)
        .def("SetNull",       &CefListValue::SetNull)
        .def("SetBool",       &CefListValue::SetBool)
        .def("SetInt",        &CefListValue::SetInt)
        .def("SetDouble",     &CefListValue::SetDouble)
        .def("SetString",     &CefListValue::SetString)
        .def("SetBinary",     &CefListValue::SetBinary)
        .def("SetDictionary", &CefListValue::SetDictionary)
        .def("SetList",       &CefListValue::SetList);

    m.attr("CefValueType") = m.attr("cef_value_type_t");
}
