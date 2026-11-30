cmake_minimum_required(VERSION 3.21)

project(cefpy LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)

# Currently the only platform supported is Windows, it can be 64 or 32 bits
# depending on the compiler used.
if(CMAKE_SIZEOF_VOID_P EQUAL 8)
    set(CEF_PLATFORM "windows64")
else()
    set(CEF_PLATFORM "windows32")
endif()

#
# Download the Chromium Embedded Framework, only once per version.
#

set(CEF_VERSION      "150.0.25+g326fdac+chromium-150.0.7871.290")
set(CEF_DISTRIBUTION "cef_binary_${CEF_VERSION}_${CEF_PLATFORM}_minimal")
set(CEF_DOWNLOAD_DIR "${CMAKE_SOURCE_DIR}/third_party")
set(CEF_ROOT         "${CEF_DOWNLOAD_DIR}/${CEF_DISTRIBUTION}")

if(NOT EXISTS ${CEF_ROOT})
    set(CEF_ARCHIVE "${CEF_DOWNLOAD_DIR}/${CEF_DISTRIBUTION}.tar.bz2")
    string(REPLACE "+" "%2B" CEF_URL "https://cef-builds.spotifycdn.com/${CEF_DISTRIBUTION}.tar.bz2")

    file(DOWNLOAD "${CEF_URL}.sha1" "${CEF_ARCHIVE}.sha1")
    file(STRINGS  "${CEF_ARCHIVE}.sha1" CEF_SHA1)
    file(DOWNLOAD "${CEF_URL}" "${CEF_ARCHIVE}" EXPECTED_HASH SHA1=${CEF_SHA1} SHOW_PROGRESS)

    file(ARCHIVE_EXTRACT INPUT "${CEF_ARCHIVE}" DESTINATION ${CEF_DOWNLOAD_DIR})
    file(REMOVE "${CEF_ARCHIVE}" "${CEF_ARCHIVE}.sha1")
endif()

#
# Setup CEF without the sandbox and with the same runtime as Python (/MD).
#

set(USE_SANDBOX              OFF  CACHE BOOL   "" FORCE)
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory(${CEF_LIBCEF_DLL_WRAPPER_PATH} libcef_dll_wrapper)
target_include_directories(libcef_dll_wrapper PUBLIC ${CEF_INCLUDE_PATH})

#
# CEF launches this executable for its renderer, GPU... processes, otherwise it
# would launch python.exe again.
#

add_executable(cef_subprocess WIN32 src/subprocess.cpp)
SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)
target_link_libraries(cef_subprocess PRIVATE libcef_dll_wrapper ${CEF_LIB_RELEASE} ${CEF_STANDARD_LIBS})

# CEF requires the executable to declare Windows 10+ support with a manifest.
add_custom_command(
    TARGET  cef_subprocess POST_BUILD
    COMMAND mt.exe -nologo -manifest "${CMAKE_SOURCE_DIR}/src/compatibility.manifest" "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
)

#
# Python module. CEF's target properties aren't used here because they disable
# RTTI and exceptions, which pybind11 needs.
#

find_package(Python COMPONENTS Interpreter Development.Module REQUIRED)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_cef src/module.cpp)
target_link_libraries(_cef PRIVATE libcef_dll_wrapper ${CEF_LIB_RELEASE})

#
# Everything goes inside the cef package, CEF needs its files next to each other.
#

list(TRANSFORM CEF_BINARY_FILES PREPEND "${CEF_BINARY_DIR_RELEASE}/")

install(TARGETS   _cef cef_subprocess     DESTINATION cef)
install(FILES     ${CEF_BINARY_FILES}     DESTINATION cef)
install(DIRECTORY "${CEF_RESOURCE_DIR}/"  DESTINATION cef)
