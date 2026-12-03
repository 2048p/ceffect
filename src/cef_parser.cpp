#include "cef_python.h"

#include "include/cef_parser.h"

void
BindCefParser(py::module_& m)
{
    m.def("CefFormatUrlForSecurityDisplay", &CefFormatUrlForSecurityDisplay);
    m.def("CefGetMimeType",                 &CefGetMimeType);
    m.def("CefURIEncode",                   &CefURIEncode);
    m.def("CefURIDecode",                   &CefURIDecode);

    // The data and its size come together in a Python buffer.
    m.def("CefBase64Encode", [](py::buffer data)
    {
        py::buffer_info info = data.request();
        return CefBase64Encode(info.ptr, info.size * info.itemsize);
    });
}
