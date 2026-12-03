// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_request.h"

void
BindCefRequest(py::module_& m)
{
    py::module_ builtins = py::module_::import("builtins");
    py::object  list     = builtins.attr("list");

    py::class_<CefRequest, CefRefPtr<CefRequest>> request(m, "CefRequest");

    request
        .def_static("Create",            &CefRequest::Create)
        .def("IsReadOnly",               &CefRequest::IsReadOnly)
        .def("GetURL",                   &CefRequest::GetURL)
        .def("SetURL",                   &CefRequest::SetURL)
        .def("GetMethod",                &CefRequest::GetMethod)
        .def("SetMethod",                &CefRequest::SetMethod)
        .def("SetReferrer",              &CefRequest::SetReferrer)
        .def("GetReferrerURL",           &CefRequest::GetReferrerURL)
        .def("GetReferrerPolicy",        &CefRequest::GetReferrerPolicy)
        .def("GetPostData",              &CefRequest::GetPostData)
        .def("SetPostData",              &CefRequest::SetPostData)
        .def("GetHeaderMap",             ByReference(&CefRequest::GetHeaderMap))
        .def("SetHeaderMap",             &CefRequest::SetHeaderMap)
        .def("GetHeaderByName",          &CefRequest::GetHeaderByName)
        .def("SetHeaderByName",          &CefRequest::SetHeaderByName)
        .def("Set",                      &CefRequest::Set)
        .def("GetFlags",                 &CefRequest::GetFlags)
        .def("SetFlags",                 &CefRequest::SetFlags)
        .def("GetFirstPartyForCookies",  &CefRequest::GetFirstPartyForCookies)
        .def("SetFirstPartyForCookies",  &CefRequest::SetFirstPartyForCookies)
        .def("GetResourceType",          &CefRequest::GetResourceType)
        .def("GetTransitionType",        &CefRequest::GetTransitionType)
        .def("GetIdentifier",            &CefRequest::GetIdentifier);

    request.attr("HeaderMap")      = list[builtins.attr("tuple")[py::make_tuple(builtins.attr("str"), builtins.attr("str"))]];
    request.attr("ReferrerPolicy") = m.attr("cef_referrer_policy_t");
    request.attr("ResourceType")   = m.attr("cef_resource_type_t");
    request.attr("TransitionType") = m.attr("cef_transition_type_t");

    py::class_<CefPostDataElement, CefRefPtr<CefPostDataElement>> element(m, "CefPostDataElement");

    element
        .def_static("Create",    &CefPostDataElement::Create)
        .def("IsReadOnly",       &CefPostDataElement::IsReadOnly)
        .def("SetToEmpty",       &CefPostDataElement::SetToEmpty)
        .def("SetToFile",        &CefPostDataElement::SetToFile)
        .def("SetToBytes",       [](CefPostDataElement& self, size_t size, py::buffer bytes)
        {
            self.SetToBytes(size, Buffer(bytes, size, false));
        })
        .def("GetType",          &CefPostDataElement::GetType)
        .def("GetFile",          &CefPostDataElement::GetFile)
        .def("GetBytesCount",    &CefPostDataElement::GetBytesCount)
        .def("GetBytes",         [](CefPostDataElement& self, size_t size, py::buffer bytes)
        {
            return self.GetBytes(size, Buffer(bytes, size, true));
        });

    element.attr("Type") = m.attr("cef_postdataelement_type_t");

    py::class_<CefPostData, CefRefPtr<CefPostData>> post_data(m, "CefPostData");

    post_data
        .def_static("Create",        &CefPostData::Create)
        .def("IsReadOnly",           &CefPostData::IsReadOnly)
        .def("HasExcludedElements",  &CefPostData::HasExcludedElements)
        .def("GetElementCount",      &CefPostData::GetElementCount)
        .def("GetElements",          ByReference(&CefPostData::GetElements))
        .def("RemoveElement",        &CefPostData::RemoveElement)
        .def("AddElement",           &CefPostData::AddElement)
        .def("RemoveElements",       &CefPostData::RemoveElements);

    post_data.attr("ElementVector") = list[element];
}
