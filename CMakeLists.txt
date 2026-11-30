cmake_minimum_required(VERSION 3.28)

project(cefpy LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)

set(CEF_VERSION "150.0.25+g326fdac+chromium-150.0.7871.290")

if(CMAKE_SIZEOF_VOID_P EQUAL 8)
    set(CEF_PLATFORM "windows64")
    set(CEF_SHA1     "da097cdd92aeb35b0f5f79791144428d8e6949e2")
else()
    set(CEF_PLATFORM "windows32")
    set(CEF_SHA1     "b5c60baae448d65daf6dd57fafcda9e0c8af149e")
endif()

string(REPLACE "+" "%2B" CEF_URL "https://cef-builds.spotifycdn.com/cef_binary_${CEF_VERSION}_${CEF_PLATFORM}_minimal.tar.bz2")

include(FetchContent)
FetchContent_Declare(cef URL "${CEF_URL}" URL_HASH SHA1=${CEF_SHA1} SOURCE_SUBDIR none)
FetchContent_MakeAvailable(cef)

set(CEF_ROOT                 "${cef_SOURCE_DIR}")
set(USE_SANDBOX              OFF   CACHE BOOL   "" FORCE)
set(USE_ATL                  OFF   CACHE BOOL   "" FORCE)
set(CEF_RUNTIME_LIBRARY_FLAG "/MD" CACHE STRING "" FORCE)

list(APPEND CMAKE_MODULE_PATH "${CEF_ROOT}/cmake")
find_package(CEF REQUIRED)

add_subdirectory("${CEF_LIBCEF_DLL_WRAPPER_PATH}" libcef_dll_wrapper)

target_include_directories(libcef_dll_wrapper PUBLIC "${CEF_INCLUDE_PATH}")
target_link_libraries(libcef_dll_wrapper PUBLIC "${CEF_LIB_RELEASE}" ${CEF_STANDARD_LIBS})

add_executable(cef_subprocess WIN32 src/subprocess.cpp)
SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)
target_link_libraries(cef_subprocess PRIVATE libcef_dll_wrapper)
target_link_options(cef_subprocess PRIVATE /IGNORE:4199)

add_custom_command(TARGET cef_subprocess POST_BUILD
    COMMAND mt.exe -nologo -manifest "${PROJECT_SOURCE_DIR}/src/compatibility.manifest"
            "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
)

find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_cef
    src/module.cpp
    src/cef_types.cpp
    src/cef_win.cpp
    src/cef_values.cpp
    src/cef_request_context.cpp
    src/cef_browser.cpp
    src/cef_life_span_handler.cpp
    src/cef_client.cpp
    src/cef_browser_process_handler.cpp
    src/cef_app.cpp
)
target_link_libraries(_cef PRIVATE libcef_dll_wrapper)

list(TRANSFORM CEF_BINARY_FILES PREPEND "${CEF_BINARY_DIR_RELEASE}/")

install(TARGETS   _cef cef_subprocess    DESTINATION cef)
install(FILES     ${CEF_BINARY_FILES}    DESTINATION cef)
install(DIRECTORY "${CEF_RESOURCE_DIR}/" DESTINATION cef)
