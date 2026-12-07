// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <pybind11/pybind11.h>

#include <cstddef>

// A memoryview of memory CEF lends to a call into Python. The object behind
// it counts every view made of it, slices and copies of the view included,
// so it knows if one outlives the call.
pybind11::object
CefPyLendMemory(const void* data, size_t size, bool readonly);

// Gives the memory back: the view is released and no other can be made.
// True when one made before is still alive.
bool
CefPyReturnMemory(pybind11::handle lent_view);

// Memory a struct passed to a call points to (CefCursorInfo::buffer), lent
// the same way: until it's given back the struct's field is the same view
// every time, after it None.
void
CefPyLendFieldMemory(const void* data, size_t size, bool readonly);

pybind11::object
CefPyGetFieldMemory(const void* data);

bool
CefPyReturnFieldMemory(const void* data);
