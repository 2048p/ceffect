# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

add_executable(cef_subprocess cefpy_subprocess.cc cefpy_subprocess_linux.cc)

SET_EXECUTABLE_TARGET_PROPERTIES(cef_subprocess)

target_link_libraries(cef_subprocess PRIVATE ${CMAKE_DL_LIBS})

install(TARGETS cef_subprocess DESTINATION cef)
