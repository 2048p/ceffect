cmake_minimum_required(VERSION 3.28)

project(cefpy LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)

#
# Chromium Embedded Framework. Only Windows is supported for now, 64 or 32 bits
# depending on the compiler.
#

set(CEF_VERSION "150.0.25+g326fdac+chromium-150.0.7871.290")

if(CMAKE_SIZEOF_VOID_P EQUAL 8)
    set(CEF_PLATFORM "windows64")
    set(CEF_SHA1     "da097cdd92aeb35b0f5f79791144428d8e6949e2")
else()
    set(CEF_PLATFORM "windows32")
    set(CEF_SHA1     "b5c60baae448d65daf6dd57fafcda9e0c8af149e")
endif()

string(REPLACE "+" "%2B" CEF_URL "https://cef-builds.spotifycdn.com/cef_binary_${CEF_VERSION}_${CEF_PLATFORM}_minimal.tar.bz2")

# Only downloaded and extracted, CEF's own CMakeLists.txt isn't used.
include(FetchContent)
FetchContent_Declare(cef URL "${CEF_URL}" URL_HASH SHA1=${CEF_SHA1} SOURCE_SUBDIR none)
FetchContent_MakeAvailable(cef)

# No sandbox, no ATL (only CEF's samples use it) and the same runtime as Python
# (/MD). They must be set before find_package.
set(USE_SANDBOX              OFF   CACHE BOOL   "" FORCE)
set(USE_ATL                  OFF   CACHE BOOL   "" FORCE)
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

set(CEF_ROOT "${cef_SOURCE_DIR}")
list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)

# Linking the wrapper is then enough to use CEF.
target_include_directories(libcef_dll_wrapper PUBLIC "${CEF_INCLUDE_PATH}")
target_link_libraries(libcef_dll_wrapper PUBLIC "${CEF_LIB_RELEASE}" ${CEF_STANDARD_LIBS})

#
# Subprocess. CEF launches it for its renderer, GPU... processes, otherwise it
# would launch python.exe again.
#

add_executable(cef_subprocess WIN32 src/subprocess.cpp)
SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)
target_link_libraries(cef_subprocess PRIVATE libcef_dll_wrapper)

# CEF delay loads DLLs this small executable never imports (LNK4199).
target_link_options(cef_subprocess PRIVATE /IGNORE:4199)

# CEF requires a manifest declaring Windows 10+ support, CEF's linker flags
# disable the default one so it's embedded after linking.
add_custom_command(TARGET cef_subprocess POST_BUILD
    COMMAND mt.exe -nologo -manifest "${PROJECT_SOURCE_DIR}/src/compatibility.manifest"
            "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
)

#
# Python module. CEF's target properties aren't used, they disable RTTI and
# exceptions which pybind11 needs.
#

find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_cef src/module.cpp)
target_link_libraries(_cef PRIVATE libcef_dll_wrapper)

#
# Everything goes inside the cef package, CEF needs its files next to each other.
#

list(TRANSFORM CEF_BINARY_FILES PREPEND "${CEF_BINARY_DIR_RELEASE}/")

install(TARGETS   _cef cef_subprocess    DESTINATION cef)
install(FILES     ${CEF_BINARY_FILES}    DESTINATION cef)
install(DIRECTORY "${CEF_RESOURCE_DIR}/" DESTINATION cef)
