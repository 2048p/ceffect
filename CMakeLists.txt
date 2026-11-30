cmake_minimum_required(VERSION 3.21)
project(cefpy LANGUAGES C CXX)

if(NOT WIN32)
    message(FATAL_ERROR "cef.py only supports Windows for now.")
endif()

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# --- CEF -------------------------------------------------------------------

set(CEF_VERSION "150.0.25+g326fdac+chromium-150.0.7871.290"
    CACHE STRING "CEF binary distribution to build against")

include(cmake/DownloadCEF.cmake)
cef_download("${CEF_VERSION}" CEF_ROOT)

# Must be set before find_package(CEF).
set(USE_SANDBOX OFF CACHE BOOL "" FORCE)                  # No sandbox / bootstrap.exe
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE) # Same CRT as Python

list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)
target_include_directories(libcef_dll_wrapper PUBLIC "${CEF_INCLUDE_PATH}")

# --- Subprocess helper -----------------------------------------------------
# CEF relaunches an executable for its renderer/GPU/utility processes. This
# is that executable, so CEF never relaunches python.exe.

add_executable(cef_subprocess WIN32 native/subprocess.cpp)
SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)
target_link_libraries(cef_subprocess PRIVATE
    libcef_dll_wrapper "${CEF_LIB_RELEASE}" ${CEF_STANDARD_LIBS})
add_custom_command(TARGET cef_subprocess POST_BUILD
    COMMAND mt.exe -nologo
            -manifest "${PROJECT_SOURCE_DIR}/native/compatibility.manifest"
            "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
    COMMENT "Embedding manifest in cef_subprocess.exe")

# --- Python extension ------------------------------------------------------
# Deliberately NOT using CEF's target macros here: they disable RTTI and C++
# exceptions, which pybind11 needs.

find_package(Python 3.10 REQUIRED COMPONENTS Interpreter Development.Module)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_cef native/module.cpp)
target_compile_definitions(_cef PRIVATE UNICODE _UNICODE NOMINMAX WIN32_LEAN_AND_MEAN)
target_link_libraries(_cef PRIVATE libcef_dll_wrapper "${CEF_LIB_RELEASE}")

# --- Install (into the wheel's cef/ package) -------------------------------

install(TARGETS _cef cef_subprocess DESTINATION cef)

foreach(file IN LISTS CEF_BINARY_FILES)
    install(FILES "${CEF_BINARY_DIR_RELEASE}/${file}" DESTINATION cef)
endforeach()

foreach(file IN LISTS CEF_RESOURCE_FILES)
    if(IS_DIRECTORY "${CEF_RESOURCE_DIR}/${file}")
        install(DIRECTORY "${CEF_RESOURCE_DIR}/${file}" DESTINATION cef)
    else()
        install(FILES "${CEF_RESOURCE_DIR}/${file}" DESTINATION cef)
    endif()
endforeach()
