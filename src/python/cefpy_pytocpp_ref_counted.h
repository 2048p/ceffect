// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <atomic>
#include <utility>

#include "python/cefpy_call.h"
#include "python/cefpy_type_casters.h"

// Calls Python's override of |name|, nothing when Python doesn't override it.
template <class Return = void, class Self, class... Args>
CefPyResult<Return>
CefPyCallOverride(const Self* self, const char* name, Args&&... call_arguments)
{
    pybind11::gil_scoped_acquire gil;
    pybind11::function           python_override = pybind11::get_override(self, name);

    if (!python_override)
        return CefPyResult<Return>();

    return CefPyCall<Return>(
        python_override,
        name,
        std::forward<Args>(call_arguments)...);
}

// A CEF class implemented in Python, CEF's references keep its Python object alive.
template <class T>
class CefPyToCppRefCounted : public T
{
public:
    void
    AddRef() const override
    {
        if (count_.fetch_add(1, std::memory_order_relaxed) != 1)
            return;

        KeepAlive();
    }

    bool
    Release() const override
    {
        int previous_count = count_.fetch_sub(1, std::memory_order_acq_rel);

        if (previous_count == 1)
        {
            delete this;
            return true;
        }

        if (previous_count != 2)
            return false;

        KeepAlive();

        return false;
    }

    bool
    HasOneRef() const override
    {
        return count_.load(std::memory_order_acquire) == 1;
    }

    bool
    HasAtLeastOneRef() const override
    {
        return count_.load(std::memory_order_acquire) >= 1;
    }

protected:
    template <class Return = void, class... Args>
    CefPyResult<Return>
    Override(const char* name, Args&&... call_arguments) const
    {
        return CefPyCallOverride<Return>(
            static_cast<const T*>(this),
            name,
            std::forward<Args>(call_arguments)...);
    }

private:
    void
    KeepAlive() const
    {
        pybind11::gil_scoped_acquire gil;

        bool held_by_cef = count_.load(std::memory_order_acquire) > 1;

        if (held_by_cef && !self_)
        {
            self_ = pybind11::cast(static_cast<const T*>(this)).release().ptr();
            return;
        }

        if (held_by_cef)
            return;

        if (!self_)
            return;

        Py_DECREF(std::exchange(self_, nullptr));
    }

    mutable std::atomic<int> count_ = 0;
    mutable PyObject*        self_  = nullptr;
};
