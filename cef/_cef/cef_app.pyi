# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

from typing_extensions import CapsuleType

from .cef_browser_process_handler import CefBrowserProcessHandler
from .cef_command_line import CefCommandLine
from .cef_render_process_handler import CefRenderProcessHandler
from .cef_scheme import CefSchemeRegistrar
from .internal.cef_types import CefSettings

if sys.platform == 'win32':
    from .internal.cef_win import CefMainArgs
elif sys.platform == 'linux':
    from .internal.cef_linux import CefMainArgs

class CefApp:
    """
    Implement this interface to provide handler implementations. Methods will be
    called by the process and/or thread indicated.
    """

    def __init__(self, /) -> None: ...
    def OnBeforeCommandLineProcessing(
        self, process_type: str, command_line: CefCommandLine, /
    ) -> None:
        """
        Provides an opportunity to view and/or modify command-line arguments
        before processing by CEF and Chromium. The |process_type| value will be
        empty for the browser process. Do not keep a reference to the
        CefCommandLine object passed to this method. The
        cef_settings_t.command_line_args_disabled value can be used to start with
        an empty command-line object. Any values specified in CefSettings that
        equate to command-line arguments will be set before this method is called.
        Be cautious when using this method to modify command-line arguments for
        non-browser processes as this may result in undefined behavior including
        crashes.
        """

    def OnRegisterCustomSchemes(self, registrar: CefSchemeRegistrar, /) -> None:
        """
        Provides an opportunity to register custom schemes. Do not keep a
        reference to the |registrar| object. This method is called on the main
        thread for each process and the registered schemes should be the same
        across all processes.
        """

    def GetBrowserProcessHandler(self, /) -> CefBrowserProcessHandler | None:
        """
        Return the handler for functionality specific to the browser process. This
        method is called on multiple threads in the browser process.
        """

    def GetRenderProcessHandler(self, /) -> CefRenderProcessHandler | None:
        """
        Return the handler for functionality specific to the render process. This
        method is called on the render process main thread.
        """

def CefExecuteProcess(
    args: CefMainArgs, application: CefApp | None, windows_sandbox_info: CapsuleType | None, /
) -> int:
    """
    This function should be called from the application entry point function to
    execute a secondary process. It can be used to run secondary processes from
    the browser client executable (default behavior) or from a separate
    executable specified by the cef_settings_t.browser_subprocess_path value. If
    called for the browser process (identified by no "type" command-line value)
    it will return immediately with a value of -1. If called for a recognized
    secondary process it will block until the process should exit and then
    return the process exit code. The |application| parameter may be empty. The
    |windows_sandbox_info| parameter is only used on Windows and may be NULL
    (see cef_sandbox_win.h for details).
    """

def CefInitialize(
    args: CefMainArgs,
    settings: CefSettings,
    application: CefApp | None,
    windows_sandbox_info: CapsuleType | None,
    /,
) -> bool:
    """
    This function should be called on the main application thread to initialize
    the CEF browser process. The |application| parameter may be empty. Returns
    true if initialization succeeds. Returns false if initialization fails or if
    early exit is desired (for example, due to process singleton relaunch
    behavior). If this function returns false then the application should exit
    immediately without calling any other CEF functions except, optionally,
    CefGetExitCode. The |windows_sandbox_info| parameter is only used on Windows
    and may be NULL (see cef_sandbox_win.h for details).
    """

def CefGetExitCode() -> int:
    """
    This function can optionally be called on the main application thread after
    CefInitialize to retrieve the initialization exit code. When CefInitialize
    returns true the exit code will be 0 (CEF_RESULT_CODE_NORMAL_EXIT).
    Otherwise, see cef_resultcode_t for possible exit code values including
    browser process initialization errors and normal early exit conditions (such
    as CEF_RESULT_CODE_NORMAL_EXIT_PROCESS_NOTIFIED for process singleton
    relaunch behavior).
    """

def CefShutdown() -> None:
    """
    This function should be called on the main application thread to shut down
    the CEF browser process before the application exits. Do not call any
    other CEF functions after calling this function.
    """

def CefDoMessageLoopWork() -> None:
    """
    Perform a single iteration of CEF message loop processing. This function is
    provided for cases where the CEF message loop must be integrated into an
    existing application message loop. Use of this function is not recommended
    for most users; use either the CefRunMessageLoop() function or
    cef_settings_t.multi_threaded_message_loop if possible. When using this
    function care must be taken to balance performance against excessive CPU
    usage. It is recommended to enable the cef_settings_t.external_message_pump
    option when using this function so that
    CefBrowserProcessHandler::OnScheduleMessagePumpWork() callbacks can
    facilitate the scheduling process. This function should only be called on
    the main application thread and only if CefInitialize() is called with a
    cef_settings_t.multi_threaded_message_loop value of false. This function
    will not block.
    """

def CefRunMessageLoop() -> None:
    """
    Run the CEF message loop. Use this function instead of an application-
    provided message loop to get the best balance between performance and CPU
    usage. This function should only be called on the main application thread
    and only if CefInitialize() is called with a
    cef_settings_t.multi_threaded_message_loop value of false. This function
    will block until a quit message is received by the system.
    """

def CefQuitMessageLoop() -> None:
    """
    Quit the CEF message loop that was started by calling CefRunMessageLoop().
    This function should only be called on the main application thread and only
    if CefRunMessageLoop() was used.
    """

def CefSetNestableTasksAllowed(allowed: bool, /) -> None:
    """
    Set to true before calling OS APIs on the CEF UI thread that will enter a
    native message loop (see usage restrictions below). Set to false after
    exiting the native message loop. On Windows, use the CefSetOSModalLoop
    function instead in cases like native top menus where resize of the browser
    content is not required, or in cases like printer APIs where reentrancy
    safety cannot be guaranteed.

    Nested processing of Chromium tasks is disabled by default because common
    controls and/or printer functions may use nested native message loops that
    lead to unplanned reentrancy. This function re-enables nested processing in
    the scope of an upcoming native message loop. It must only be used in cases
    where the stack is reentrancy safe and processing nestable tasks is
    explicitly safe. Do not use in cases (like the printer example) where an OS
    API may experience unplanned reentrancy as a result of a new task executing
    immediately.

    For instance,
    - The UI thread is running a message loop.
    - It receives a task #1 and executes it.
    - The task #1 implicitly starts a nested message loop. For example, via
      Windows APIs such as MessageBox or GetSaveFileName, or default handling
      of a user-initiated drag/resize operation (e.g. DefWindowProc handling of
      WM_SYSCOMMAND for SC_MOVE/SC_SIZE).
    - The UI thread receives a task #2 before or while in this second message
      loop.
    - With NestableTasksAllowed set to true, the task #2 will run right away.
      Otherwise, it will be executed right after task #1 completes at "thread
      message loop level".
    """
