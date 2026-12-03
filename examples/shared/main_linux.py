# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import sys

import cef
from examples.shared import app_factory
from examples.shared.client_manager import ClientManager
from examples.shared.main_util import CreateCommandLine, GetProcessType, ProcessType


class XErrorEvent(ctypes.Structure):
    _fields_ = [
        ('type', ctypes.c_int),
        ('display', ctypes.c_void_p),
        ('resourceid', ctypes.c_ulong),
        ('serial', ctypes.c_ulong),
        ('error_code', ctypes.c_ubyte),
        ('request_code', ctypes.c_ubyte),
        ('minor_code', ctypes.c_ubyte),
    ]


XErrorHandler = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.POINTER(XErrorEvent))
XIOErrorHandler = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p)

libX11 = ctypes.CDLL('libX11.so.6')
libX11.XSetErrorHandler.argtypes = [XErrorHandler]
libX11.XSetIOErrorHandler.argtypes = [XIOErrorHandler]


@XErrorHandler
def XErrorHandlerImpl(display: int, event: 'ctypes._Pointer[XErrorEvent]') -> int:
    print(
        'X error received:',
        f'type {event.contents.type},',
        f'serial {event.contents.serial},',
        f'error_code {event.contents.error_code},',
        f'request_code {event.contents.request_code},',
        f'minor_code {event.contents.minor_code}',
        file=sys.stderr,
    )
    return 0


@XIOErrorHandler
def XIOErrorHandlerImpl(display: int) -> int:
    return 0


# Entry point function for all processes.
def main(argc: int, argv: list[str]) -> int:
    # Provide CEF with command-line arguments.
    main_args = cef.CefMainArgs(argc, argv)

    # Create a temporary CommandLine object.
    command_line = CreateCommandLine(main_args)

    # Create a CefApp of the correct process type.
    match GetProcessType(command_line):
        case ProcessType.PROCESS_TYPE_BROWSER:
            app = app_factory.CreateBrowserProcessApp()
        case ProcessType.PROCESS_TYPE_RENDERER:
            app = app_factory.CreateRendererProcessApp()
        case ProcessType.PROCESS_TYPE_OTHER:
            app = app_factory.CreateOtherProcessApp()

    # CEF applications have multiple sub-processes (render, plugin, GPU, etc)
    # that share the same executable. This function checks the command-line and,
    # if this is a sub-process, executes the appropriate logic.
    exit_code = cef.CefExecuteProcess(main_args, app, None)
    if exit_code >= 0:
        # The sub-process has completed so return here.
        return exit_code

    # Install xlib error handlers so that the application won't be terminated
    # on non-fatal errors.
    libX11.XSetErrorHandler(XErrorHandlerImpl)
    libX11.XSetIOErrorHandler(XIOErrorHandlerImpl)

    # Create the singleton manager instance.
    manager = ClientManager()

    # Specify CEF global settings here.
    settings = cef.CefSettings()

    # The sandbox needs chrome-sandbox installed setuid root, ceffect doesn't
    # ship it.
    settings.no_sandbox = True

    # Initialize the CEF browser process. The first browser instance will be
    # created in CefBrowserProcessHandler::OnContextInitialized() after CEF has
    # been initialized. May return false if initialization fails or if early exit
    # is desired (for example, due to process singleton relaunch behavior).
    if not cef.CefInitialize(main_args, settings, app, None):
        return 1

    # Run the CEF message loop. This will block until CefQuitMessageLoop() is
    # called.
    cef.CefRunMessageLoop()

    # Shut down CEF.
    cef.CefShutdown()

    del manager
    return 0
