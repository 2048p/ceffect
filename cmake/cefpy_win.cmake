# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

set(CEF_OTHER_OS "linux")

if(CMAKE_SIZEOF_VOID_P EQUAL 8)
    set(CEF_PLATFORM "windows64")
    set(CEF_SHA1     "da097cdd92aeb35b0f5f79791144428d8e6949e2")
else()
    set(CEF_PLATFORM "windows32")
    set(CEF_SHA1     "b5c60baae448d65daf6dd57fafcda9e0c8af149e")
endif()

# Before find_package, /MD is Python's runtime.
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

# /Zc:enumTypes keeps CEF's flags past 0x7FFFFFFF unsigned, MSVC makes them negative
# ints otherwise.
set(CEF_WRAPPER_DEFINITIONS NOMINMAX WIN32_LEAN_AND_MEAN)
set(CEF_WRAPPER_OPTIONS     /Zc:enumTypes)

# ceffect.dll embeds Python to run the app in every process.
set(CEF_PYTHON_COMPONENTS Interpreter Development.Module Development.Embed)

# CEF's sandbox only runs with bootstrap.exe as the executable.
set(CEF_SANDBOX_FILES bootstrap.exe)
