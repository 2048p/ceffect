# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A browser inside a tkinter app: tkinter draws the toolbar and status bar, CEF
# draws the page into a tkinter frame as a child window.
#
# Each runs its own message loop on its own thread. tkinter keeps the main
# thread, CEF gets a UI thread of its own (multi_threaded_message_loop). CEF's
# callbacks queue what tkinter has to show and tkinter runs it, browser calls
# from tkinter are posted to CEF's UI thread. Neither thread ever waits on the
# other.

import ctypes
import functools
import queue
import sys
import threading
import tkinter
import tkinter.ttk
from collections.abc import Callable

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

user32 = ctypes.WinDLL('user32')
user32.SetWindowPos.argtypes = [ctypes.c_void_p, ctypes.c_void_p, *[ctypes.c_int] * 4, ctypes.c_uint]

SWP_NOZORDER = 0x4
SWP_NOACTIVATE = 0x10

HOME = 'https://www.python.org'


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefLoadHandler):
    def __init__(self, ui: 'BrowserWindow') -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefLoadHandler.__init__(self)

        self.ui = ui

