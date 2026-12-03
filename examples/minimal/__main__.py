# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Port of cef-project's examples/minimal. This file is its CMakeLists.txt: it
# picks the sources the executable is built from and runs it.
#
#     python -m examples.minimal

import ctypes
import sys

from examples.shared import app_factory

from .app_browser_minimal import CreateBrowserProcessApp
from .app_other_minimal import CreateOtherProcessApp
from .app_renderer_minimal import CreateRendererProcessApp
from .main_minimal import wWinMain

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

sys.exit(wWinMain(kernel32.GetModuleHandleW(None)))
