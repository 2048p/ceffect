# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Port of cef-project's examples/scheme_handler. This file is its
# CMakeLists.txt: it picks the sources the executable is built from and runs it.
#
#     python -m examples.scheme_handler

import ctypes
import sys

from examples.minimal.main_minimal import wWinMain
from examples.shared import app_factory

from .app_browser_impl import CreateBrowserProcessApp
from .app_subprocess_impl import CreateOtherProcessApp, CreateRendererProcessApp

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

sys.exit(wWinMain(kernel32.GetModuleHandleW(None)))
