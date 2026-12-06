// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/lent_memory.h"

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
GetBuffer(PyObject* self, Py_buffer* view, int flags)
{
    auto* memory = reinterpret_cast<CefPyLentMemory*>(self);

    if (!memory->data)
    {
        view->obj = nullptr;
        PyErr_SetString(PyExc_ValueError, "CEF only lends this memory during the call it was passed to");
        return -1;
    }

    if (PyBuffer_FillInfo(view, self, memory->data, memory->size, memory->readonly, flags) != 0)
        return -1;

    ++memory->views;
    return 0;
}

static void
ReleaseBuffer(PyObject* self, Py_buffer*)
{
    --reinterpret_cast<CefPyLentMemory*>(self)->views;
}

static void
Deallocate(PyObject* self)
{
    PyTypeObject* type = Py_TYPE(self);

    type->tp_free(self);
    Py_DECREF(type);
}

static PyTypeObject*
GetLentMemoryType()
{
    static PyType_Slot slots[] = {
        {Py_bf_getbuffer,     reinterpret_cast<void*>(GetBuffer)},
        {Py_bf_releasebuffer, reinterpret_cast<void*>(ReleaseBuffer)},
        {Py_tp_dealloc,       reinterpret_cast<void*>(Deallocate)},
        {0,                   nullptr},
    };

    static PyType_Spec spec = {"cef._cef._LentMemory", sizeof(CefPyLentMemory), 0, Py_TPFLAGS_DEFAULT, slots};

    PYBIND11_CONSTINIT static py::gil_safe_call_once_and_store<py::object> storage;

    py::handle type = storage
        .call_once_and_store_result([]() -> py::object
        {
            PyObject* type = PyType_FromSpec(&spec);

            if (!type)
                throw py::error_already_set();

            return py::reinterpret_steal<py::object>(type);
        })
        .get_stored();

    return reinterpret_cast<PyTypeObject*>(type.ptr());
}

py::object
CefPyLendMemory(const void* data, size_t size, bool readonly)
{
    PyTypeObject* type   = GetLentMemoryType();
    PyObject*     memory = type->tp_alloc(type, 0);

    if (!memory)
        throw py::error_already_set();

    py::object owner = py::reinterpret_steal<py::object>(memory);
    auto*      lent  = reinterpret_cast<CefPyLentMemory*>(memory);

    lent->data     = const_cast<void*>(data);
    lent->size     = static_cast<Py_ssize_t>(size);
    lent->readonly = readonly;
    lent->views    = 0;

    PyObject* view = PyMemoryView_FromObject(memory);

    if (!view)
        throw py::error_already_set();

    return py::reinterpret_steal<py::object>(view);
}

bool
CefPyReturnMemory(py::handle view)
{
    auto* lent = reinterpret_cast<CefPyLentMemory*>(PyMemoryView_GET_BASE(view.ptr()));

    // Views made from this one keep it from being released, they're counted below.
    try
    {
        view.attr("release")();
    }
    catch (py::error_already_set&)
    {
    }

    lent->data = nullptr;
    return lent->views > 0;
}

// Only touched with the GIL held.
static std::map<const void*, py::object>&
GetFieldMemory()
{
    static auto* lent = new std::map<const void*, py::object>();
    return *lent;
}

void
CefPyLendFieldMemory(const void* data, size_t size, bool readonly)
{
    if (data)
        GetFieldMemory()[data] = CefPyLendMemory(data, size, readonly);
}

py::object
CefPyGetFieldMemory(const void* data)
{
    auto lent = GetFieldMemory().find(data);
    return lent == GetFieldMemory().end() ? py::none() : lent->second;
}

bool
CefPyReturnFieldMemory(const void* data)
{
    auto lent = GetFieldMemory().find(data);

    if (lent == GetFieldMemory().end())
        return false;

    py::object view = std::move(lent->second);
    GetFieldMemory().erase(lent);
    return CefPyReturnMemory(view);
}
