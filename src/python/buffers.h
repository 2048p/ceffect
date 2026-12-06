// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <cstddef>
#include <string>
#include <tuple>
#include <type_traits>
#include <utility>

#include "python/lent_memory.h"

// Memory CEF hands to Python. Passed to a call it's lent, and given back when the call returns.
// Raised once lent memory is given back with a view of it still alive.
inline void
CefPyThrowMemoryOutlived()
{
    throw pybind11::buffer_error("a view of the memory CEF lent to the call outlived it, CEF frees that memory: keep a "
                                 "copy instead, bytes(view)");
}

// Memory CEF lends a call into Python, a memoryview of it that is taken back when the call returns.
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
    Finish(pybind11::handle view) const
    {
        if (!view.is_none() && CefPyReturnMemory(view))
            CefPyThrowMemoryOutlived();
    }

    const void* data;
    size_t      size;
    bool        readonly = false;
};

// Memory Python hands to CEF, None is an empty buffer. Python can't free or move it while CEF has it.
template <class T>
struct CefPyBuffer
{
    operator T*() const
    {
        return data;
    }

    void
    CheckSize(size_t required) const
    {
        if (required > size)
            throw pybind11::value_error("buffer must hold at least " + std::to_string(required) + " bytes");
    }

    T*              data = nullptr;
    size_t          size = 0;
    pybind11::buffer_info view;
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
    else
    {
        return false;
    }
}

// A buffer holds as many bytes as the size next to it says, the one after it or before it when it's last.
template <size_t I, class... Args>
void
CheckBufferSizeAt(const std::tuple<const Args&...>& args)
{
    if constexpr (kIsCefPyBuffer<std::tuple_element_t<I, std::tuple<Args...>>>)
    {
        if constexpr (IsBufferSizeAt<I + 1, Args...>())
            std::get<I>(args).CheckSize(static_cast<size_t>(std::get<I + 1>(args)));
        else if constexpr (IsBufferSizeAt<I - 1, Args...>())
            std::get<I>(args).CheckSize(static_cast<size_t>(std::get<I - 1>(args)));
    }
}

// Raises when a buffer Python passed is smaller than the size CEF is told next to it.
template <class... Args>
void
CefPyCheckBufferSizes(const Args&... args)
{
    [&]<size_t... I>(std::index_sequence<I...>)
    {
        (CheckBufferSizeAt<I, Args...>(std::tie(args...)), ...);
    }(std::index_sequence_for<Args...>());
}

// The buffer protocol of a CEF object that hands out its memory through |data| and |size|.
template <class Class, class Data, class Size>
auto
CefPyBufferOf(Data (Class::*data)(), Size (Class::*size)(), bool readonly, const char* invalid)
{
    return [=](Class& self)
    {
        if (!(self.*data)())
            throw pybind11::buffer_error(invalid);

        return pybind11::buffer_info((self.*data)(), 1, "B", static_cast<pybind11::ssize_t>((self.*size)()), readonly);
    };
}

// That object's |data| method: a memoryview of the object, None when it has no memory.
template <class Class, class Data>
auto
CefPyMemoryOf(Data (Class::*data)())
{
    return [=](pybind11::object self) -> pybind11::object
    {
        if (!(self.cast<Class&>().*data)())
            return pybind11::none();

        return pybind11::memoryview(self);
    };
}

namespace pybind11::detail
{
    template <>
    struct type_caster<CefPyMemory>
    {
        PYBIND11_TYPE_CASTER(CefPyMemory, const_name("memoryview | None"));

        bool
        load(handle, bool)
        {
            return false;
        }

        static handle
        cast(CefPyMemory source, return_value_policy, handle)
        {
            if (!source.data)
                return none().release();

            void*   data = const_cast<void*>(source.data);
            ssize_t size = static_cast<ssize_t>(source.size);

            return memoryview::from_memory(data, size, source.readonly).release();
        }
    };

    template <class T>
    struct type_caster<CefPyBuffer<T>>
    {
        PYBIND11_TYPE_CASTER(CefPyBuffer<T>, const_name("collections.abc.Buffer | None"));

        bool
        load(handle source, bool)
        {
            if (source.is_none())
                return true;

            if (!PyObject_CheckBuffer(source.ptr()))
                return false;

            value.view = reinterpret_borrow<buffer>(source).request(!std::is_const_v<T>);

            if (!PyBuffer_IsContiguous(value.view.view(), 'C'))
                throw value_error("buffer must be contiguous");

            value.data = value.view.ptr;
            value.size = static_cast<size_t>(value.view.view()->len);
            return true;
        }
    };
}
