// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_drag_data.h"

void
BindCefDragData(py::module_& m)
{
    py::class_<CefDragData, CefRefPtr<CefDragData>>(m, "CefDragData")
        .def_static("Create",        &CefDragData::Create)
        .def("Clone",                &CefDragData::Clone)
        .def("IsReadOnly",           &CefDragData::IsReadOnly)
        .def("IsLink",               &CefDragData::IsLink)
        .def("IsFragment",           &CefDragData::IsFragment)
        .def("IsFile",               &CefDragData::IsFile)
        .def("GetLinkURL",           &CefDragData::GetLinkURL)
        .def("GetLinkTitle",         &CefDragData::GetLinkTitle)
        .def("GetLinkMetadata",      &CefDragData::GetLinkMetadata)
        .def("GetFragmentText",      &CefDragData::GetFragmentText)
        .def("GetFragmentHtml",      &CefDragData::GetFragmentHtml)
        .def("GetFragmentBaseURL",   &CefDragData::GetFragmentBaseURL)
        .def("GetFileName",          &CefDragData::GetFileName)
        .def("GetFileContents",      &CefDragData::GetFileContents)
        .def("GetFileNames",         ByReference(&CefDragData::GetFileNames))
        .def("GetFilePaths",         ByReference(&CefDragData::GetFilePaths))
        .def("SetLinkURL",           &CefDragData::SetLinkURL)
        .def("SetLinkTitle",         &CefDragData::SetLinkTitle)
        .def("SetLinkMetadata",      &CefDragData::SetLinkMetadata)
        .def("SetFragmentText",      &CefDragData::SetFragmentText)
        .def("SetFragmentHtml",      &CefDragData::SetFragmentHtml)
        .def("SetFragmentBaseURL",   &CefDragData::SetFragmentBaseURL)
        .def("ResetFileContents",    &CefDragData::ResetFileContents)
        .def("AddFile",              &CefDragData::AddFile)
        .def("ClearFilenames",       &CefDragData::ClearFilenames)
        .def("GetImage",             &CefDragData::GetImage)
        .def("GetImageHotspot",      &CefDragData::GetImageHotspot)
        .def("HasImage",             &CefDragData::HasImage);
}
