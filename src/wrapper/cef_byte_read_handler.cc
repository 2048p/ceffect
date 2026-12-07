// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_byte_read_handler.h"

// Holds the bytes for as long as CEF reads them, Python can't free or resize them meanwhile.
class CefPyBytesSource : public CefBaseRefCounted
{
public:
    CefPyBytesSource(CefPyBuffer<const void> bytes, py::object source)
        : bytes_(std::move(bytes)), source_(std::move(source))
    {
    }

    ~CefPyBytesSource() override
    {
        py::gil_scoped_acquire gil;

        bytes_  = {};
        source_ = {};
    }

private:
    CefPyBuffer<const void> bytes_;
    py::object              source_;

    IMPLEMENT_REFCOUNTING(CefPyBytesSource);
};

static CefRefPtr<CefByteReadHandler>
CreateByteReadHandler(py::buffer bytes, size_t size, py::object source)
{
    CefPyBuffer<const void> bytes_buffer = bytes.cast<CefPyBuffer<const void>>();

    bytes_buffer.CheckSize(size);

    return new CefByteReadHandler(
        static_cast<const unsigned char*>(bytes_buffer.data),
        size,
        new CefPyBytesSource(std::move(bytes_buffer), source));
}

void
BindCefByteReadHandler(py::module_& m)
{
    py::class_<
        CefByteReadHandler,
        CefReadHandler,
        CefRefPtr<CefByteReadHandler>>(m, "CefByteReadHandler")
        .def(py::init(&CreateByteReadHandler));
}
