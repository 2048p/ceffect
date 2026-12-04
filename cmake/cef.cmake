# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

set(CEF_VERSION "150.0.25+g326fdac+chromium-150.0.7871.290")

set(CEF_URL "https://cef-builds.spotifycdn.com/cef_binary_${CEF_VERSION}_${CEF_PLATFORM}_minimal.tar.bz2")

# The CDN reads "+" as a space.
string(REPLACE "+" "%2B" CEF_URL "${CEF_URL}")

# Download only, CEF's own CMakeLists.txt builds the samples.
include(FetchContent)
FetchContent_Declare(cef URL "${CEF_URL}" URL_HASH SHA1=${CEF_SHA1} SOURCE_SUBDIR none)
FetchContent_MakeAvailable(cef)

set(CEF_ROOT "${cef_SOURCE_DIR}")
list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)

target_include_directories(libcef_dll_wrapper PUBLIC "${CEF_INCLUDE_PATH}")
target_link_libraries     (libcef_dll_wrapper PUBLIC "${CEF_LIB_RELEASE}" ${CEF_STANDARD_LIBS})
target_compile_definitions(libcef_dll_wrapper PUBLIC ${CEF_WRAPPER_DEFINITIONS})
target_compile_options    (libcef_dll_wrapper PUBLIC ${CEF_WRAPPER_OPTIONS})

option(CEF_DCHECK "Build with CEF's DCHECKs on" OFF)

if(CEF_DCHECK)
    target_compile_definitions(libcef_dll_wrapper PUBLIC DCHECK_ALWAYS_ON)
endif()
