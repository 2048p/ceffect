# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Another OS's files end in its name, cef_linux.cc isn't built on Windows.
file(GLOB_RECURSE CEF_BINDINGS CONFIGURE_DEPENDS cef_*.cc python/*.cc)
list(FILTER CEF_BINDINGS EXCLUDE REGEX "_(${CEF_OTHER_OS})\\.cc$")

pybind11_add_module(_cef cefpy_module.cc ${CEF_BINDINGS})
target_include_directories(_cef PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries     (_cef PRIVATE libcef_dll_wrapper)
set_target_properties     (_cef PROPERTIES INSTALL_RPATH "$ORIGIN")

# pybind11's own GIL bookkeeping frees the main thread's state on Python 3.15.
target_compile_definitions(_cef PRIVATE PYBIND11_SIMPLE_GIL_MANAGEMENT)

install(TARGETS _cef DESTINATION cef)
