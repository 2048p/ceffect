// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_dom.h"

class CefDOMVisitorPyToCpp : public CefPyToCppRefCounted<CefDOMVisitor>
{
public:
    void
    Visit(CefRefPtr<CefDOMDocument> document) override
    {
        Override("Visit", document);
    }
};

void
BindCefDOM(py::module_& m)
{
    py::module_ builtins = py::module_::import("builtins");

    py::class_<
        CefDOMVisitor,
        CefDOMVisitorPyToCpp,
        CefRefPtr<CefDOMVisitor>>(m, "CefDOMVisitor")
        .def(py::init<>())
        .def("Visit", &CefDOMVisitor::Visit);

    py::class_<CefDOMDocument, CefRefPtr<CefDOMDocument>> document(m, "CefDOMDocument");

    document
        .def("GetType",                 &CefDOMDocument::GetType)
        .def("GetDocument",             &CefDOMDocument::GetDocument)
        .def("GetBody",                 &CefDOMDocument::GetBody)
        .def("GetHead",                 &CefDOMDocument::GetHead)
        .def("GetTitle",                &CefDOMDocument::GetTitle)
        .def("GetElementById",          &CefDOMDocument::GetElementById)
        .def("GetFocusedNode",          &CefDOMDocument::GetFocusedNode)
        .def("HasSelection",            &CefDOMDocument::HasSelection)
        .def("GetSelectionStartOffset", &CefDOMDocument::GetSelectionStartOffset)
        .def("GetSelectionEndOffset",   &CefDOMDocument::GetSelectionEndOffset)
        .def("GetSelectionAsMarkup",    &CefDOMDocument::GetSelectionAsMarkup)
        .def("GetSelectionAsText",      &CefDOMDocument::GetSelectionAsText)
        .def("GetBaseURL",              &CefDOMDocument::GetBaseURL)
        .def("GetCompleteURL",          &CefDOMDocument::GetCompleteURL);

    document.attr("Type") = m.attr("cef_dom_document_type_t");

    py::class_<CefDOMNode, CefRefPtr<CefDOMNode>> node(m, "CefDOMNode");

    node
        .def("GetType",                   &CefDOMNode::GetType)
        .def("IsText",                    &CefDOMNode::IsText)
        .def("IsElement",                 &CefDOMNode::IsElement)
        .def("IsEditable",                &CefDOMNode::IsEditable)
        .def("IsFormControlElement",      &CefDOMNode::IsFormControlElement)
        .def("GetFormControlElementType", &CefDOMNode::GetFormControlElementType)
        .def("IsSame",                    &CefDOMNode::IsSame)
        .def("GetName",                   &CefDOMNode::GetName)
        .def("GetValue",                  &CefDOMNode::GetValue)
        .def("SetValue",                  &CefDOMNode::SetValue)
        .def("GetAsMarkup",               &CefDOMNode::GetAsMarkup)
        .def("GetDocument",               &CefDOMNode::GetDocument)
        .def("GetParent",                 &CefDOMNode::GetParent)
        .def("GetPreviousSibling",        &CefDOMNode::GetPreviousSibling)
        .def("GetNextSibling",            &CefDOMNode::GetNextSibling)
        .def("HasChildren",               &CefDOMNode::HasChildren)
        .def("GetFirstChild",             &CefDOMNode::GetFirstChild)
        .def("GetLastChild",              &CefDOMNode::GetLastChild)
        .def("GetElementTagName",         &CefDOMNode::GetElementTagName)
        .def("HasElementAttributes",      &CefDOMNode::HasElementAttributes)
        .def("HasElementAttribute",       &CefDOMNode::HasElementAttribute)
        .def("GetElementAttribute",       &CefDOMNode::GetElementAttribute)
        .def("GetElementAttributes",      CefPyWrap(&CefDOMNode::GetElementAttributes))
        .def("SetElementAttribute",       &CefDOMNode::SetElementAttribute)
        .def("GetElementInnerText",       &CefDOMNode::GetElementInnerText)
        .def("GetElementBounds",          &CefDOMNode::GetElementBounds);

    node.attr("AttributeMap")    = builtins.attr("dict")[py::make_tuple(
        builtins.attr("str"),
        builtins.attr("str"))];
    node.attr("Type")            = m.attr("cef_dom_node_type_t");
    node.attr("FormControlType") = m.attr("cef_dom_form_control_type_t");
}
