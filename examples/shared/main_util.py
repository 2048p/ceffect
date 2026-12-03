# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import enum

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetCommandLineW.restype = ctypes.c_wchar_p

# These flags must match the Chromium values.
kProcessType = 'type'
kRendererProcess = 'renderer'


# Create a new CommandLine object for use before CEF initialization.
def CreateCommandLine(main_args: cef.CefMainArgs) -> cef.CefCommandLine:
    command_line = cef.CefCommandLine.CreateCommandLine()
    command_line.InitFromString(kernel32.GetCommandLineW())
    return command_line


# Process types that may have different CefApp instances.
class ProcessType(enum.Enum):
    PROCESS_TYPE_BROWSER = enum.auto()
    PROCESS_TYPE_RENDERER = enum.auto()
    PROCESS_TYPE_OTHER = enum.auto()


