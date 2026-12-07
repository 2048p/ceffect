# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

set(CEF_OTHER_OS "win")

set(CEF_PLATFORM "linux64")
set(CEF_SHA1     "3c98f7f25b4d3adca95bfdf4dd93465056b09a75")

# GCC only emits the wrapper's RTTI in the wrapper, pybind11 needs it.
set(CEF_WRAPPER_OPTIONS -frtti)

set(CEF_PYTHON_COMPONENTS Interpreter Development.Module)

# libcef.so comes with 1.1 GB of debug info.
set(CEF_STRIP_FILES libcef.so)
