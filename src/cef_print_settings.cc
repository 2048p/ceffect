// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_print_settings.h"

void
BindCefPrintSettings(py::module_& m)
{
    py::class_<CefPrintSettings, CefRefPtr<CefPrintSettings>> settings(m, "CefPrintSettings");

    settings.attr("ColorModel") = m.attr("cef_color_model_t");
    settings.attr("DuplexMode") = m.attr("cef_duplex_mode_t");

    settings
        .def_static("Create",            &CefPrintSettings::Create)
        .def("IsValid",                  &CefPrintSettings::IsValid)
        .def("IsReadOnly",               &CefPrintSettings::IsReadOnly)
        .def("SetOrientation",           &CefPrintSettings::SetOrientation)
        .def("IsLandscape",              &CefPrintSettings::IsLandscape)
        .def("SetPrinterPrintableArea",  &CefPrintSettings::SetPrinterPrintableArea)
        .def("SetDeviceName",            &CefPrintSettings::SetDeviceName)
        .def("GetDeviceName",            &CefPrintSettings::GetDeviceName)
        .def("SetDPI",                   &CefPrintSettings::SetDPI)
        .def("GetDPI",                   &CefPrintSettings::GetDPI)
        .def("SetPageRanges",            &CefPrintSettings::SetPageRanges)
        .def("GetPageRangesCount",       &CefPrintSettings::GetPageRangesCount)
        .def("GetPageRanges",            CefPyWrap(&CefPrintSettings::GetPageRanges))
        .def("SetSelectionOnly",         &CefPrintSettings::SetSelectionOnly)
        .def("IsSelectionOnly",          &CefPrintSettings::IsSelectionOnly)
        .def("SetCollate",               &CefPrintSettings::SetCollate)
        .def("WillCollate",              &CefPrintSettings::WillCollate)
        .def("SetColorModel",            &CefPrintSettings::SetColorModel)
        .def("GetColorModel",            &CefPrintSettings::GetColorModel)
        .def("SetCopies",                &CefPrintSettings::SetCopies)
        .def("GetCopies",                &CefPrintSettings::GetCopies)
        .def("SetDuplexMode",            &CefPrintSettings::SetDuplexMode)
        .def("GetDuplexMode",            &CefPrintSettings::GetDuplexMode);
}
