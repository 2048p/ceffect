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

    // The void* is any Python buffer. A data_size past its end would read out of
    // bounds like in C++, but here it'd take Python down with it.
    m.def("CefBase64Encode", [](py::buffer data, size_t data_size)
    {
        py::buffer_info info = data.request();

        if (!PyBuffer_IsContiguous(info.view(), 'C') || data_size > static_cast<size_t>(info.view()->len))
            throw py::value_error("data must be contiguous and hold at least data_size bytes");

        return CefBase64Encode(info.ptr, data_size);
    });
}
