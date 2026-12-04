// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/wrapper/cef_byte_read_handler.h"

class CefPyBytesSource : public CefBaseRefCounted
{
public:
    CefPyBytesSource(py::object bytes, py::object source) : bytes_(std::move(bytes)), source_(std::move(source))
    {
    }

    ~CefPyBytesSource() override
    {
        py::gil_scoped_acquire gil;
        bytes_  = {};
        source_ = {};
    }

private:
    py::object bytes_;
    py::object source_;

    IMPLEMENT_REFCOUNTING(CefPyBytesSource);
};

void
BindCefByteReadHandler(py::module_& m)
{
    py::class_<CefByteReadHandler, CefReadHandler, CefRefPtr<CefByteReadHandler>>(m, "CefByteReadHandler")
        .def(py::init([](py::buffer bytes, size_t size, py::object source)
        {
            CefPyBuffer<const void> data = bytes.cast<CefPyBuffer<const void>>();
            data.CheckSize(size);

            return CefRefPtr<CefByteReadHandler>(new CefByteReadHandler(static_cast<const unsigned char*>(data.data), size,
                                                                        new CefPyBytesSource(bytes, source)));
        }));
}
