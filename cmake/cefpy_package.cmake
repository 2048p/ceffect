# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# What python -m cef install downloads when the package comes without CEF.
string(JOIN " " CEF_FILE_NAMES ${CEF_BINARY_FILES} ${CEF_SANDBOX_FILES} ${CEF_RESOURCE_FILES})

configure_file("${CMAKE_CURRENT_LIST_DIR}/_cef_binary.py.in" _cef_binary.py @ONLY)
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/_cef_binary.py" DESTINATION cef/build)

option(CEF_BUNDLE "Put CEF's binaries in the package" ON)

if(CEF_BUNDLE)
    set(CEF_PROGRAMS ${CEF_BINARY_FILES} ${CEF_SANDBOX_FILES})
    list(TRANSFORM CEF_PROGRAMS PREPEND "${CEF_BINARY_DIR_RELEASE}/")

    install(PROGRAMS  ${CEF_PROGRAMS}        DESTINATION cef)
    install(DIRECTORY "${CEF_RESOURCE_DIR}/" DESTINATION cef)

    configure_file("${CMAKE_CURRENT_LIST_DIR}/cefpy_strip.cmake.in" cefpy_strip.cmake @ONLY)
    install(SCRIPT "${CMAKE_CURRENT_BINARY_DIR}/cefpy_strip.cmake")
endif()
