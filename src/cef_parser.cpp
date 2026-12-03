// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_parser.h"

void
BindCefParser(py::module_& m)
{
    m.def("CefFormatUrlForSecurityDisplay", &CefFormatUrlForSecurityDisplay);
    m.def("CefGetMimeType",                 &CefGetMimeType);
    m.def("CefURIEncode",                   &CefURIEncode);
    m.def("CefURIDecode",                   &CefURIDecode);
    m.def("CefBase64Encode", [](py::buffer data, size_t data_size)
    {
        return CefBase64Encode(Buffer(data, data_size, false), data_size);
    });
}
