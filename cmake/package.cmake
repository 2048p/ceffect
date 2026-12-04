# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# What python -m cef install downloads when the package comes without CEF.
string(JOIN "', '" CEF_BINARY_NAMES ${CEF_BINARY_FILES})
file(CONFIGURE OUTPUT _cef_binary.py @ONLY CONTENT [[NAME = 'cef_binary_@CEF_VERSION@_@CEF_PLATFORM@'
URL = '@CEF_URL@'
SHA1 = '@CEF_SHA1@'
FILES = ['@CEF_BINARY_NAMES@']
]])

install(FILES "${CMAKE_CURRENT_BINARY_DIR}/_cef_binary.py" DESTINATION cef)

option(CEF_BUNDLE "Put CEF's binaries in the package" ON)

if(CEF_BUNDLE)
    list(TRANSFORM CEF_BINARY_FILES PREPEND "${CEF_BINARY_DIR_RELEASE}/")

    install(PROGRAMS  ${CEF_BINARY_FILES}    DESTINATION cef)
    install(DIRECTORY "${CEF_RESOURCE_DIR}/" DESTINATION cef)

    foreach(file IN LISTS CEF_STRIP_FILES)
        install(CODE "execute_process(COMMAND \"${CMAKE_STRIP}\" --strip-unneeded \"\${CMAKE_INSTALL_PREFIX}/cef/${file}\")")
    endforeach()
endif()
