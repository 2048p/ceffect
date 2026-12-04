# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

set_target_properties(cef_subprocess PROPERTIES WIN32_EXECUTABLE ON)

# Python's DLL only loads when cef_subprocess runs the main script.
set(PYTHON_DLL "python${Python_VERSION_MAJOR}${Python_VERSION_MINOR}.dll")

target_link_libraries(cef_subprocess PRIVATE Python::Python delayimp)
target_link_options  (cef_subprocess PRIVATE /DELAYLOAD:${PYTHON_DLL} /IGNORE:4199)

# CEF's linker flags drop the default manifest, Chromium's goes in after linking.
add_custom_command(TARGET cef_subprocess POST_BUILD
    COMMAND mt.exe -nologo -manifest "${CMAKE_CURRENT_SOURCE_DIR}/compatibility.manifest"
            "-outputresource:$<TARGET_FILE:cef_subprocess>;#1"
)
