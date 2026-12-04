# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

add_executable(cef_subprocess WIN32 subprocess_win.cc)

# Python's DLL loads only once cef_subprocess knows it's running the main script.
target_link_libraries(cef_subprocess PRIVATE Python::Python delayimp)
target_link_options  (cef_subprocess PRIVATE /DELAYLOAD:python${Python_VERSION_MAJOR}${Python_VERSION_MINOR}.dll /IGNORE:4199)

# CEF's linker flags drop the default manifest, Chromium's goes in after linking.
add_custom_command(TARGET cef_subprocess POST_BUILD
    COMMAND mt.exe -nologo -manifest "${CMAKE_CURRENT_SOURCE_DIR}/compatibility.manifest"
            "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
)
