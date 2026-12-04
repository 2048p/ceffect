# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

cmake_minimum_required(VERSION 3.28)

project(ceffect)

set(CMAKE_CXX_STANDARD 20)

include(cmake/cef.cmake)

# cef_subprocess embeds Python on Windows to run the main script.
if(WIN32)
    find_package(Python REQUIRED COMPONENTS Interpreter Development.Module Development.Embed)
else()
    find_package(Python REQUIRED COMPONENTS Interpreter Development.Module)
endif()

find_package(pybind11 CONFIG REQUIRED)

add_subdirectory(src)
add_subdirectory(src/subprocess)

include(cmake/package.cmake)
