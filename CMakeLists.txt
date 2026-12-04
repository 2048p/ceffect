# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

cmake_minimum_required(VERSION 3.28)

project(ceffect LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)

set(CEF_VERSION "150.0.25+g326fdac+chromium-150.0.7871.290")

if(WIN32 AND CMAKE_SIZEOF_VOID_P EQUAL 8)
    set(CEF_PLATFORM "windows64")
    set(CEF_SHA1     "da097cdd92aeb35b0f5f79791144428d8e6949e2")
elseif(WIN32)
    set(CEF_PLATFORM "windows32")
    set(CEF_SHA1     "b5c60baae448d65daf6dd57fafcda9e0c8af149e")
else()
    set(CEF_PLATFORM "linux64")
    set(CEF_SHA1     "3c98f7f25b4d3adca95bfdf4dd93465056b09a75")
endif()

# The CDN reads "+" as a space.
string(REPLACE "+" "%2B" CEF_URL "https://cef-builds.spotifycdn.com/cef_binary_${CEF_VERSION}_${CEF_PLATFORM}_minimal.tar.bz2")

# Download only, CEF's own CMakeLists.txt builds the samples.
include(FetchContent)
FetchContent_Declare(cef URL "${CEF_URL}" URL_HASH SHA1=${CEF_SHA1} SOURCE_SUBDIR none)
FetchContent_MakeAvailable(cef)

# Before find_package, /MD is Python's runtime.
set(CEF_ROOT                 "${cef_SOURCE_DIR}")
set(USE_SANDBOX              OFF   CACHE BOOL   "" FORCE)
set(USE_ATL                  OFF   CACHE BOOL   "" FORCE)
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)

target_include_directories(libcef_dll_wrapper PUBLIC "${CEF_INCLUDE_PATH}")
target_link_libraries     (libcef_dll_wrapper PUBLIC "${CEF_LIB_RELEASE}")

# /Zc:enumTypes keeps CEF's flags past 0x7FFFFFFF unsigned, MSVC makes them negative
# ints otherwise. GCC only emits the wrapper's RTTI in the wrapper, pybind11 needs it.
if(WIN32)
    target_compile_definitions(libcef_dll_wrapper PUBLIC NOMINMAX WIN32_LEAN_AND_MEAN)
    target_compile_options    (libcef_dll_wrapper PUBLIC /Zc:enumTypes)
    target_link_libraries     (libcef_dll_wrapper PUBLIC ${CEF_STANDARD_LIBS})
else()
    target_compile_options    (libcef_dll_wrapper PRIVATE -frtti)
endif()

option(CEF_DCHECK "Build with CEF's DCHECKs on" OFF)

if(CEF_DCHECK)
    target_compile_definitions(libcef_dll_wrapper PUBLIC DCHECK_ALWAYS_ON)
endif()

# CEF launches this for its renderer, GPU... processes, otherwise it would
# launch python.exe again.
if(WIN32)
    find_package(Python REQUIRED COMPONENTS Interpreter Development.Module Development.Embed)

    add_executable(cef_subprocess WIN32 src/subprocess_win.cpp)
    target_include_directories(cef_subprocess PRIVATE "${CEF_INCLUDE_PATH}")
    target_link_libraries     (cef_subprocess PRIVATE Python::Python delayimp)
    target_link_options       (cef_subprocess PRIVATE /IGNORE:4199 /DELAYLOAD:python${Python_VERSION_MAJOR}${Python_VERSION_MINOR}.dll)

    # CEF's linker flags drop the default manifest, Chromium's goes in after linking.
    add_custom_command(TARGET cef_subprocess POST_BUILD
        COMMAND mt.exe -nologo -manifest "${PROJECT_SOURCE_DIR}/src/compatibility.manifest"
                "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
    )
else()
    find_package(Python REQUIRED COMPONENTS Interpreter Development.Module)

    # CEF's rpath "." would load a libcef.so from the working folder.
    list(REMOVE_ITEM CEF_LINKER_FLAGS "-Wl,-rpath,.")

    add_executable(cef_subprocess src/subprocess_linux.cpp)
    target_include_directories(cef_subprocess PRIVATE "${CEF_INCLUDE_PATH}")
    target_link_libraries     (cef_subprocess PRIVATE ${CMAKE_DL_LIBS})
endif()

SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)

find_package(pybind11 CONFIG REQUIRED)

file(GLOB_RECURSE CEF_BINDINGS CONFIGURE_DEPENDS src/cef_*.cpp)

if(WIN32)
    list(FILTER CEF_BINDINGS EXCLUDE REGEX "linux\\.cpp$")
else()
    list(FILTER CEF_BINDINGS EXCLUDE REGEX "win\\.cpp$")
endif()

pybind11_add_module(_cef src/module.cpp ${CEF_BINDINGS})
target_include_directories(_cef PRIVATE src)
target_link_libraries     (_cef PRIVATE libcef_dll_wrapper)
set_target_properties     (_cef PROPERTIES INSTALL_RPATH "$ORIGIN")

# pybind11's own GIL bookkeeping frees the main thread's state on Python 3.15.
target_compile_definitions(_cef PRIVATE PYBIND11_SIMPLE_GIL_MANAGEMENT)

# No sandbox, no chrome-sandbox.
list(REMOVE_ITEM CEF_BINARY_FILES chrome-sandbox)

string(JOIN "', '" CEF_BINARY_NAMES ${CEF_BINARY_FILES})
file(CONFIGURE OUTPUT _cef_binary.py @ONLY CONTENT [[NAME = 'cef_binary_@CEF_VERSION@_@CEF_PLATFORM@'
URL = '@CEF_URL@'
SHA1 = '@CEF_SHA1@'
FILES = ['@CEF_BINARY_NAMES@']
]])

install(TARGETS _cef cef_subprocess                           DESTINATION cef)
install(FILES   "${CMAKE_CURRENT_BINARY_DIR}/_cef_binary.py" DESTINATION cef)

option(CEF_BUNDLE "Put CEF's binaries in the package" ON)

if(CEF_BUNDLE)
    list(TRANSFORM CEF_BINARY_FILES PREPEND "${CEF_BINARY_DIR_RELEASE}/")

    install(FILES     ${CEF_BINARY_FILES}    DESTINATION cef)
    install(DIRECTORY "${CEF_RESOURCE_DIR}/" DESTINATION cef)

    # libcef.so comes with 1.1 GB of debug info.
    if(NOT WIN32)
        install(CODE "execute_process(COMMAND \"${CMAKE_STRIP}\" --strip-unneeded \"\${CMAKE_INSTALL_PREFIX}/cef/libcef.so\")")
    endif()
endif()
