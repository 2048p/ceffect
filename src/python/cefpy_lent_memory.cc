// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_lent_memory.h"

#include <pybind11/gil_safe_call_once.h>

#include <map>

namespace py = pybind11;

struct CefPyLentMemory
{
    PyObject_HEAD
    void*      data;
    Py_ssize_t size;
    bool       readonly;
    Py_ssize_t views;
};

static int
GetBuffer(PyObject* self, Py_buffer* buffer_view, int flags)
{
    auto* lent_memory = reinterpret_cast<CefPyLentMemory*>(self);

    if (!lent_memory->data)
    {
        buffer_view->obj = nullptr;
        PyErr_SetString(
            PyExc_ValueError,
            "CEF only lends this memory during the call it was passed to");
        return -1;
    }

    if (PyBuffer_FillInfo(
            buffer_view,
            self,
            lent_memory->data,
            lent_memory->size,
            lent_memory->readonly,
            flags) != 0)
        return -1;

    ++lent_memory->views;

    return 0;
}

static void
ReleaseBuffer(PyObject* self, Py_buffer*)
{
    --reinterpret_cast<CefPyLentMemory*>(self)->views;
}

static PyTypeObject*
GetLentMemoryType()
{
    static PyType_Slot slots[] = {
        {Py_bf_getbuffer,     reinterpret_cast<void*>(GetBuffer)},
        {Py_bf_releasebuffer, reinterpret_cast<void*>(ReleaseBuffer)},
        {0,                   nullptr},
    };

    static PyType_Spec spec = {
        "cef._cef._LentMemory",
        sizeof(CefPyLentMemory),
        0,
        Py_TPFLAGS_DEFAULT,
        slots,
    };

    PYBIND11_CONSTINIT static py::gil_safe_call_once_and_store<py::object> storage;

    return reinterpret_cast<PyTypeObject*>(
        storage
            .call_once_and_store_result([]() -> py::object
            {
                PyObject* lent_memory_type = PyType_FromSpec(&spec);

                if (!lent_memory_type)
                    throw py::error_already_set();

                return py::reinterpret_steal<py::object>(lent_memory_type);
            })
            .get_stored()
            .ptr());
}

py::object
CefPyLendMemory(const void* data, size_t size, bool readonly)
{
    PyTypeObject* lent_memory_type = GetLentMemoryType();
    auto          memory_object    = py::reinterpret_steal<py::object>(
        lent_memory_type->tp_alloc(lent_memory_type, 0));

    if (!memory_object)
        throw py::error_already_set();

    auto* lent_memory = reinterpret_cast<CefPyLentMemory*>(memory_object.ptr());

    lent_memory->data     = const_cast<void*>(data);
    lent_memory->size     = static_cast<Py_ssize_t>(size);
    lent_memory->readonly = readonly;

    return py::memoryview(memory_object);
}

bool
CefPyReturnMemory(py::handle lent_view)
{
    auto* lent_memory = reinterpret_cast<CefPyLentMemory*>(
        PyMemoryView_GET_BASE(lent_view.ptr()));

    // Views made from this one keep it from being released, they're counted below.
    try
    {
        lent_view.attr("release")();
    }
    catch (py::error_already_set&)
    {
    }

    lent_memory->data = nullptr;

    return lent_memory->views > 0;
}

// Only touched with the GIL held.
static std::map<const void*, py::object>&
GetFieldMemory()
{
    static auto* field_memory = new std::map<const void*, py::object>();

    return *field_memory;
}

void
CefPyLendFieldMemory(const void* data, size_t size, bool readonly)
{
    if (!data)
        return;

    GetFieldMemory()[data] = CefPyLendMemory(data, size, readonly);
}

py::object
CefPyGetFieldMemory(const void* data)
{
    auto lent_entry = GetFieldMemory().find(data);

    if (lent_entry == GetFieldMemory().end())
        return py::none();

    return lent_entry->second;
}

bool
CefPyReturnFieldMemory(const void* data)
{
    auto lent_entry = GetFieldMemory().find(data);

    if (lent_entry == GetFieldMemory().end())
        return false;

    py::object lent_view = std::move(lent_entry->second);

    GetFieldMemory().erase(lent_entry);

    return CefPyReturnMemory(lent_view);
}
