// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_xml_reader.h"

void
BindCefXmlReader(py::module_& m)
{
    using Index  = int;
    using Name   = const CefString&;
    using Reader = CefXmlReader;

    py::class_<CefXmlReader, CefRefPtr<CefXmlReader>> reader(m, "CefXmlReader");

    reader.attr("EncodingType") = m.attr("cef_xml_encoding_type_t");
    reader.attr("NodeType")     = m.attr("cef_xml_node_type_t");

    reader
        .def_static("Create",         &Reader::Create)
        .def("MoveToNextNode",        &Reader::MoveToNextNode)
        .def("Close",                 &Reader::Close)
        .def("HasError",              &Reader::HasError)
        .def("GetError",              &Reader::GetError)
        .def("GetType",               &Reader::GetType)
        .def("GetDepth",              &Reader::GetDepth)
        .def("GetLocalName",          &Reader::GetLocalName)
        .def("GetPrefix",             &Reader::GetPrefix)
        .def("GetQualifiedName",      &Reader::GetQualifiedName)
        .def("GetNamespaceURI",       &Reader::GetNamespaceURI)
        .def("GetBaseURI",            &Reader::GetBaseURI)
        .def("GetXmlLang",            &Reader::GetXmlLang)
        .def("IsEmptyElement",        &Reader::IsEmptyElement)
        .def("HasValue",              &Reader::HasValue)
        .def("GetValue",              &Reader::GetValue)
        .def("HasAttributes",         &Reader::HasAttributes)
        .def("GetAttributeCount",     &Reader::GetAttributeCount)
        .def("GetAttribute",          py::overload_cast<Index>(&Reader::GetAttribute))
        .def("GetAttribute",          py::overload_cast<Name>(&Reader::GetAttribute))
        .def("GetAttribute",          py::overload_cast<Name, Name>(&Reader::GetAttribute))
        .def("GetInnerXml",           &Reader::GetInnerXml)
        .def("GetOuterXml",           &Reader::GetOuterXml)
        .def("GetLineNumber",         &Reader::GetLineNumber)
        .def("MoveToAttribute",       py::overload_cast<Index>(&Reader::MoveToAttribute))
        .def("MoveToAttribute",       py::overload_cast<Name>(&Reader::MoveToAttribute))
        .def("MoveToAttribute",       py::overload_cast<Name, Name>(&Reader::MoveToAttribute))
        .def("MoveToFirstAttribute",  &Reader::MoveToFirstAttribute)
        .def("MoveToNextAttribute",   &Reader::MoveToNextAttribute)
        .def("MoveToCarryingElement", &Reader::MoveToCarryingElement);
}
