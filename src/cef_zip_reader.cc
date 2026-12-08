// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_zip_reader.h"

void
BindCefZipReader(py::module_& m)
{
    py::class_<CefZipReader, CefRefPtr<CefZipReader>>(m, "CefZipReader")
        .def_static("Create",       &CefZipReader::Create)
        .def("MoveToFirstFile",     &CefZipReader::MoveToFirstFile)
        .def("MoveToNextFile",      &CefZipReader::MoveToNextFile)
        .def("MoveToFile",          &CefZipReader::MoveToFile)
        .def("Close",               &CefZipReader::Close)
        .def("GetFileName",         &CefZipReader::GetFileName)
        .def("GetFileSize",         &CefZipReader::GetFileSize)
        .def("GetFileLastModified", &CefZipReader::GetFileLastModified)
        .def("OpenFile",            &CefZipReader::OpenFile)
        .def("CloseFile",           &CefZipReader::CloseFile)
        .def("ReadFile",            CefPyWrap(&CefZipReader::ReadFile))
        .def("Tell",                &CefZipReader::Tell)
        .def("Eof",                 &CefZipReader::Eof);
}
