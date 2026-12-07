// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_stream.h"

class CefReadHandlerPyToCpp : public CefPyToCppRefCounted<CefReadHandler>
{
public:
    size_t
    Read(void* ptr, size_t size, size_t n) override
    {
        return Override<size_t>(
            "Read",
            CefPyMemory{ptr, size * n},
            size,
            n)
            .value_or(0);
    }

    int
    Seek(int64_t offset, int whence) override
    {
        return Override<int>("Seek", offset, whence).value_or(-1);
    }

    int64_t
    Tell() override
    {
        return Override<int64_t>("Tell").value_or(-1);
    }

    int
    Eof() override
    {
        return Override<int>("Eof").value_or(1);
    }

    bool
    MayBlock() override
    {
        return Override<bool>("MayBlock").value_or(false);
    }
};

class CefWriteHandlerPyToCpp : public CefPyToCppRefCounted<CefWriteHandler>
{
public:
    size_t
    Write(const void* ptr, size_t size, size_t n) override
    {
        return Override<size_t>(
            "Write",
            CefPyMemory{ptr, size * n, true},
            size,
            n)
            .value_or(0);
    }

    int
    Seek(int64_t offset, int whence) override
    {
        return Override<int>("Seek", offset, whence).value_or(-1);
    }

    int64_t
    Tell() override
    {
        return Override<int64_t>("Tell").value_or(-1);
    }

    int
    Flush() override
    {
        return Override<int>("Flush").value_or(-1);
    }

    bool
    MayBlock() override
    {
        return Override<bool>("MayBlock").value_or(false);
    }
};

template <class Class>
auto
ReadInto()
{
    return [](Class& self, CefPyBuffer<void> ptr, size_t size, size_t n)
    {
        ptr.CheckSize(size * n);

        return self.Read(ptr, size, n);
    };
}

template <class Class>
auto
WriteFrom()
{
    return [](Class& self, CefPyBuffer<const void> ptr, size_t size, size_t n)
    {
        ptr.CheckSize(size * n);

        return self.Write(ptr, size, n);
    };
}

void
BindCefStream(py::module_& m)
{
    py::class_<
        CefReadHandler,
        CefReadHandlerPyToCpp,
        CefRefPtr<CefReadHandler>>(m, "CefReadHandler")
        .def(py::init<>())
        .def("Read",     ReadInto<CefReadHandler>())
        .def("Seek",     &CefReadHandler::Seek)
        .def("Tell",     &CefReadHandler::Tell)
        .def("Eof",      &CefReadHandler::Eof)
        .def("MayBlock", &CefReadHandler::MayBlock);

    py::class_<
        CefStreamReader,
        CefRefPtr<CefStreamReader>>(m, "CefStreamReader")
        .def_static("CreateForFile",    &CefStreamReader::CreateForFile)
        .def_static("CreateForData",    [](CefPyBuffer<const void> data, size_t size)
        {
            // CEF copies it, it only needs to be readable.
            data.CheckSize(size);

            return CefStreamReader::CreateForData(
                const_cast<void*>(data.data),
                size);
        })
        .def_static("CreateForHandler", &CefStreamReader::CreateForHandler)
        .def("Read",                    ReadInto<CefStreamReader>())
        .def("Seek",                    &CefStreamReader::Seek)
        .def("Tell",                    &CefStreamReader::Tell)
        .def("Eof",                     &CefStreamReader::Eof)
        .def("MayBlock",                &CefStreamReader::MayBlock);

    py::class_<
        CefWriteHandler,
        CefWriteHandlerPyToCpp,
        CefRefPtr<CefWriteHandler>>(m, "CefWriteHandler")
        .def(py::init<>())
        .def("Write",    WriteFrom<CefWriteHandler>())
        .def("Seek",     &CefWriteHandler::Seek)
        .def("Tell",     &CefWriteHandler::Tell)
        .def("Flush",    &CefWriteHandler::Flush)
        .def("MayBlock", &CefWriteHandler::MayBlock);

    py::class_<
        CefStreamWriter,
        CefRefPtr<CefStreamWriter>>(m, "CefStreamWriter")
        .def_static("CreateForFile",    &CefStreamWriter::CreateForFile)
        .def_static("CreateForHandler", &CefStreamWriter::CreateForHandler)
        .def("Write",                   WriteFrom<CefStreamWriter>())
        .def("Seek",                    &CefStreamWriter::Seek)
        .def("Tell",                    &CefStreamWriter::Tell)
        .def("Flush",                   &CefStreamWriter::Flush)
        .def("MayBlock",                &CefStreamWriter::MayBlock);
}
