# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# CEF's sandbox only runs with its bootstrap.exe as the executable, every
# process runs this DLL through it, like a C++ app built with USE_SANDBOX.
add_library(ceffect SHARED cefpy_subprocess.cc cefpy_subprocess_win.cc)

SET_LIBRARY_TARGET_PROPERTIES(ceffect)

# Python's DLL only loads when ceffect runs Python.
set(PYTHON_DLL "python${Python_VERSION_MAJOR}${Python_VERSION_MINOR}.dll")

target_link_libraries(ceffect PRIVATE Python::Python delayimp ntdll bcrypt)
target_link_options  (ceffect PRIVATE /DELAYLOAD:${PYTHON_DLL} /IGNORE:4199)

# bootstrap.exe finds its DLL by its own name, like a C++ app's cefsimple.exe.
# With python.exe as the browser process CEF's subprocesses get no --module to
# find it by.
install(FILES    $<TARGET_FILE:ceffect>                     DESTINATION cef)
install(PROGRAMS "${CEF_BINARY_DIR_RELEASE}/bootstrap.exe" DESTINATION cef RENAME ceffect.exe)
