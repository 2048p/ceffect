# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

cmake_minimum_required(VERSION 3.28)

project(ceffect)

set(CMAKE_CXX_STANDARD 20)

if(WIN32)
    set(CEF_OS "win")
else()
    set(CEF_OS "linux")
endif()

include(cmake/cefpy_${CEF_OS}.cmake)
include(cmake/cefpy_cef.cmake)

find_package(Python REQUIRED COMPONENTS ${CEF_PYTHON_COMPONENTS})
find_package(pybind11 CONFIG REQUIRED)

add_subdirectory(src)
add_subdirectory(src/subprocess)

include(cmake/cefpy_package.cmake)
