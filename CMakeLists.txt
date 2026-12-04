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

# The CDN reads the "+" in the version as a space, so it has to be escaped.
string(REPLACE "+" "%2B" CEF_URL "https://cef-builds.spotifycdn.com/cef_binary_${CEF_VERSION}_${CEF_PLATFORM}_minimal.tar.bz2")

# SOURCE_SUBDIR points to nothing so CEF is only downloaded, its own
# CMakeLists.txt would build the samples too.
include(FetchContent)
FetchContent_Declare(cef URL "${CEF_URL}" URL_HASH SHA1=${CEF_SHA1} SOURCE_SUBDIR none)
FetchContent_MakeAvailable(cef)

# No sandbox, no ATL (only the CEF samples use it) and the same runtime as
# Python (/MD), these have to be set before find_package.
set(CEF_ROOT                 "${cef_SOURCE_DIR}")
set(USE_SANDBOX              OFF   CACHE BOOL   "" FORCE)
set(USE_ATL                  OFF   CACHE BOOL   "" FORCE)
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)

# Everything needed to use CEF goes through the wrapper.
target_include_directories(libcef_dll_wrapper PUBLIC "${CEF_INCLUDE_PATH}")
target_link_libraries     (libcef_dll_wrapper PUBLIC "${CEF_LIB_RELEASE}")

# NOMINMAX because windows.h defines min and max as macros, breaking the C++
# headers. MSVC makes every enum an int, even CEF's flags past 0x7FFFFFFF, and
# Python's IntFlag can't take them negative, /Zc:enumTypes makes those unsigned
# like the standard. On Linux CEF's standard libs are just X11, which nothing
# here calls. GCC only emits the RTTI of the wrapper's own classes
# (CefStreamResourceHandler...) in the wrapper, and pybind11 needs it.
if(WIN32)
    target_compile_definitions(libcef_dll_wrapper PUBLIC NOMINMAX WIN32_LEAN_AND_MEAN)
    target_compile_options    (libcef_dll_wrapper PUBLIC /Zc:enumTypes)
    target_link_libraries     (libcef_dll_wrapper PUBLIC ${CEF_STANDARD_LIBS})
else()
    target_compile_options    (libcef_dll_wrapper PRIVATE -frtti)
endif()

# For development, CEF's DCHECKs catch what a release build lets through: calls on
# the wrong thread, references still held at CefShutdown...
option(CEF_DCHECK "Build with CEF's DCHECKs on" OFF)

if(CEF_DCHECK)
    target_compile_definitions(libcef_dll_wrapper PUBLIC DCHECK_ALWAYS_ON)
endif()

# CEF launches this for its renderer, GPU... processes, otherwise it would
# launch python.exe again. It runs the main script there with the Python that
# started it, delay loaded since it lives wherever that Python is installed.
# libcef.dll too, it may not be next to it either. CEF delay loads DLLs it never
# imports (LNK4199). On Linux it just execs that Python, the zygote forks every
# other process from there, and only loads libcef.so itself without a script.
if(WIN32)
    find_package(Python REQUIRED COMPONENTS Interpreter Development.Module Development.Embed)

    add_executable(cef_subprocess WIN32 src/subprocess_win.cpp)
    target_link_libraries(cef_subprocess PRIVATE Python::Python libcef_dll_wrapper)
    target_link_options  (cef_subprocess PRIVATE /IGNORE:4199 /DELAYLOAD:libcef.dll
                          /DELAYLOAD:python${Python_VERSION_MAJOR}${Python_VERSION_MINOR}.dll)

    # CEF requires Chromium's compatibility manifest (Windows 10+ support), its
    # linker flags disable the default one so it's embedded after linking.
    add_custom_command(TARGET cef_subprocess POST_BUILD
        COMMAND mt.exe -nologo -manifest "${PROJECT_SOURCE_DIR}/src/compatibility.manifest"
                "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
    )
else()
    find_package(Python REQUIRED COMPONENTS Interpreter Development.Module)

    # CEF's rpath "." would load a libcef.so from whatever folder it's started
    # in, $ORIGIN below already finds ours.
    list(REMOVE_ITEM CEF_LINKER_FLAGS "-Wl,-rpath,.")

    add_executable(cef_subprocess src/subprocess_linux.cpp)
    target_include_directories(cef_subprocess PRIVATE "${CEF_INCLUDE_PATH}")
    target_link_libraries     (cef_subprocess PRIVATE ${CMAKE_DL_LIBS})
endif()

SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)

# CEF's target properties aren't used here, they disable RTTI and exceptions
# which pybind11 needs.
find_package(pybind11 CONFIG REQUIRED)

file(GLOB_RECURSE CEF_BINDINGS CONFIGURE_DEPENDS src/cef_*.cpp)

# One file per CEF header, cef_win.h, cef_linux.h... only exist on their platform.
if(WIN32)
    list(FILTER CEF_BINDINGS EXCLUDE REGEX "linux\\.cpp$")
else()
    list(FILTER CEF_BINDINGS EXCLUDE REGEX "win\\.cpp$")
endif()

pybind11_add_module(_cef src/module.cpp ${CEF_BINDINGS})
target_include_directories(_cef PRIVATE src)

# pybind11's own GIL bookkeeping trusts the thread state's gilstate_counter,
# Python 3.15 leaves it at 0 on the main thread and pybind11 frees that thread
# state. CPython's PyGILState_Ensure() gets it right.
target_compile_definitions(_cef PRIVATE PYBIND11_SIMPLE_GIL_MANAGEMENT)
target_link_libraries(_cef PRIVATE libcef_dll_wrapper)

# No sandbox means no chrome-sandbox.
set_target_properties(_cef PROPERTIES INSTALL_RPATH "$ORIGIN")
list(REMOVE_ITEM CEF_BINARY_FILES chrome-sandbox)

# What python -m cef install downloads and keeps from it, when CEF isn't in the
# package.
string(JOIN "\", \"" CEF_BINARY_NAMES ${CEF_BINARY_FILES})
file(CONFIGURE OUTPUT cef_binary.json @ONLY CONTENT [[{
    "name": "cef_binary_@CEF_VERSION@_@CEF_PLATFORM@",
    "url": "@CEF_URL@",
    "sha1": "@CEF_SHA1@",
    "files": ["@CEF_BINARY_NAMES@"]
}
]])

install(TARGETS _cef cef_subprocess                            DESTINATION cef)
install(FILES   "${CMAKE_CURRENT_BINARY_DIR}/cef_binary.json" DESTINATION cef)

# CEF is bigger than what PyPI takes, its wheels leave it out (see pyproject.toml).
option(CEF_BUNDLE "Put CEF's binaries in the package" ON)

if(CEF_BUNDLE)
    list(TRANSFORM CEF_BINARY_FILES PREPEND "${CEF_BINARY_DIR_RELEASE}/")

    install(FILES     ${CEF_BINARY_FILES}    DESTINATION cef)
    install(DIRECTORY "${CEF_RESOURCE_DIR}/" DESTINATION cef)

    # CEF's libcef.so comes with 1.1 GB of symbols and debug info pointing at .dwo
    # files it doesn't ship, libcef.dll has neither.
    if(NOT WIN32)
        install(CODE "execute_process(COMMAND \"${CMAKE_STRIP}\" --strip-unneeded \"\${CMAKE_INSTALL_PREFIX}/cef/libcef.so\")")
    endif()
endif()
