// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_image.h"

void
BindCefImage(py::module_& m)
{
    py::class_<CefImage, CefRefPtr<CefImage>>(m, "CefImage")
        .def_static("CreateImage",     &CefImage::CreateImage)
        .def("IsEmpty",                &CefImage::IsEmpty)
        .def("IsSame",                 &CefImage::IsSame)
        .def("AddBitmap",              CefPyWrap(&CefImage::AddBitmap))
        .def("AddPNG",                 CefPyWrap(&CefImage::AddPNG))
        .def("AddJPEG",                CefPyWrap(&CefImage::AddJPEG))
        .def("GetWidth",               &CefImage::GetWidth)
        .def("GetHeight",              &CefImage::GetHeight)
        .def("HasRepresentation",      &CefImage::HasRepresentation)
        .def("RemoveRepresentation",   &CefImage::RemoveRepresentation)
        .def("GetRepresentationInfo",  CefPyWrap(&CefImage::GetRepresentationInfo))
        .def("GetAsBitmap",            CefPyWrap(&CefImage::GetAsBitmap))
        .def("GetAsPNG",               CefPyWrap(&CefImage::GetAsPNG))
        .def("GetAsJPEG",              CefPyWrap(&CefImage::GetAsJPEG));
}
