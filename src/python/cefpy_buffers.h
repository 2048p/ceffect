// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <cstddef>
#include <string>
#include <tuple>
#include <type_traits>
#include <utility>

#include "python/cefpy_lent_memory.h"

// Raised once lent memory is given back with a view of it still alive.
inline void
CefPyThrowMemoryOutlived()
{
    throw pybind11::buffer_error(
        "a view of the memory CEF lent to the call outlived it, CEF frees "
        "that memory: keep a copy instead, bytes(view)");
}

// Memory CEF lends a call into Python, a memoryview of it that is taken back
// when the call returns.
struct CefPyMemory
{
    pybind11::object
    ToPython() const
    {
        if (!data)
            return pybind11::none();

        return CefPyLendMemory(data, size, readonly);
    }

    void
    Finish(pybind11::handle lent_view) const
    {
        if (lent_view.is_none())
            return;

        if (!CefPyReturnMemory(lent_view))
            return;

        CefPyThrowMemoryOutlived();
    }

    const void* data;
    size_t      size;
    bool        readonly = false;
};

// Memory Python hands to CEF, None is an empty buffer. Python can't free or
// move it while CEF has it.
template <class T>
struct CefPyBuffer
{
    CefPyBuffer() = default;

    CefPyBuffer(CefPyBuffer&& other) noexcept
    {
        *this = std::move(other);
    }

    // The buffer it had goes to |other|, released with it.
    CefPyBuffer&
    operator=(CefPyBuffer&& other) noexcept
    {
        std::swap(data, other.data);
        std::swap(size, other.size);
        std::swap(view, other.view);

        return *this;
    }

    ~CefPyBuffer()
    {
        if (!view.obj)
            return;

        PyBuffer_Release(&view);
    }

    operator T*() const
    {
        return data;
    }

    void
    CheckSize(size_t required_size) const
    {
        if (required_size > size)
            throw pybind11::value_error("buffer must hold at least " + std::to_string(required_size) + " bytes");
    }

    T*        data = nullptr;
    size_t    size = 0;
    Py_buffer view{};
};

template <class T>
constexpr bool kIsCefPyBuffer = false;

template <class T>
constexpr bool kIsCefPyBuffer<CefPyBuffer<T>> = true;

template <size_t I, class... Args>
constexpr bool
IsBufferSizeAt()
{
    if constexpr (I < sizeof...(Args))
    {
        using Arg = std::remove_cvref_t<std::tuple_element_t<I, std::tuple<Args...>>>;

        return std::is_integral_v<Arg> && !std::is_same_v<Arg, bool>;
    }

    return false;
}

// A buffer holds as many bytes as the size next to it says, the one after it
// or before it when it's last.
template <size_t I, class... Args>
void
CheckBufferSizeAt(const std::tuple<const Args&...>& call_arguments)
{
    if constexpr (kIsCefPyBuffer<std::tuple_element_t<I, std::tuple<Args...>>>)
    {
        if constexpr (IsBufferSizeAt<I + 1, Args...>())
            std::get<I>(call_arguments).CheckSize(
                static_cast<size_t>(std::get<I + 1>(call_arguments)));
        else if constexpr (IsBufferSizeAt<I - 1, Args...>())
            std::get<I>(call_arguments).CheckSize(
                static_cast<size_t>(std::get<I - 1>(call_arguments)));
    }
}

// Raises when a buffer Python passed is smaller than the size CEF is told
// next to it.
template <class... Args>
void
CefPyCheckBufferSizes(const Args&... call_arguments)
{
    [&]<size_t... I>(std::index_sequence<I...>)
    {
        (CheckBufferSizeAt<I, Args...>(std::tie(call_arguments...)), ...);
    }(std::index_sequence_for<Args...>());
}

// The buffer protocol of a CEF object that hands out its memory through
// |data_method| and |size_method|.
template <class Class, class Data, class Size>
auto
CefPyBufferOf(Data (Class::*data_method)(),
              Size (Class::*size_method)(),
              bool        readonly,
              const char* invalid_error)
{
    return [=](Class& self)
    {
        if (!(self.*data_method)())
            throw pybind11::buffer_error(invalid_error);

        return pybind11::buffer_info(
            (self.*data_method)(),
            1,
            "B",
            static_cast<pybind11::ssize_t>((self.*size_method)()),
            readonly);
    };
}

// That object's |data_method|: a memoryview of the object, None when it has
// no memory.
template <class Class, class Data>
auto
CefPyMemoryOf(Data (Class::*data_method)())
{
    return [=](pybind11::object self) -> pybind11::object
    {
        if (!(self.cast<Class&>().*data_method)())
            return pybind11::none();

        return pybind11::memoryview(self);
    };
}

namespace pybind11::detail
{
    template <class T>
    struct type_caster<CefPyBuffer<T>>
    {
        PYBIND11_TYPE_CASTER(CefPyBuffer<T>, const_name("collections.abc.Buffer | None"));

        static constexpr int kFlags = std::is_const_v<T> ? PyBUF_SIMPLE : PyBUF_WRITABLE;

        bool
        load(handle source, bool)
        {
            if (source.is_none())
                return true;

            if (!PyObject_CheckBuffer(source.ptr()))
                return false;

            // One contiguous block of bytes, or a BufferError.
            if (PyObject_GetBuffer(source.ptr(), &value.view, kFlags) != 0)
                throw error_already_set();

            value.data = static_cast<T*>(value.view.buf);
            value.size = static_cast<size_t>(value.view.len);

            return true;
        }
    };
}
