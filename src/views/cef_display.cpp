// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/views/cef_display.h"

void
BindCefDisplay(py::module_& m)
{
    py::class_<CefDisplay, CefRefPtr<CefDisplay>>(m, "CefDisplay")
        .def_static("GetPrimaryDisplay",            &CefDisplay::GetPrimaryDisplay)
        .def_static("GetDisplayNearestPoint",       &CefDisplay::GetDisplayNearestPoint)
        .def_static("GetDisplayMatchingBounds",     &CefDisplay::GetDisplayMatchingBounds)
        .def_static("GetDisplayCount",              &CefDisplay::GetDisplayCount)
        .def_static("GetAllDisplays",               ByReference(&CefDisplay::GetAllDisplays))
        .def_static("ConvertScreenPointToPixels",   &CefDisplay::ConvertScreenPointToPixels)
        .def_static("ConvertScreenPointFromPixels", &CefDisplay::ConvertScreenPointFromPixels)
        .def_static("ConvertScreenRectToPixels",    &CefDisplay::ConvertScreenRectToPixels)
        .def_static("ConvertScreenRectFromPixels",  &CefDisplay::ConvertScreenRectFromPixels)
        .def("GetID",                               &CefDisplay::GetID)
        .def("GetDeviceScaleFactor",                &CefDisplay::GetDeviceScaleFactor)
        .def("ConvertPointToPixels",                &CefDisplay::ConvertPointToPixels)
        .def("ConvertPointFromPixels",              &CefDisplay::ConvertPointFromPixels)
        .def("GetBounds",                           &CefDisplay::GetBounds)
        .def("GetWorkArea",                         &CefDisplay::GetWorkArea)
        .def("GetRotation",                         &CefDisplay::GetRotation);
}
