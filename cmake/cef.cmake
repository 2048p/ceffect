# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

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
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)

