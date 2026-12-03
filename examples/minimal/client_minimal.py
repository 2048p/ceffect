# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Port of cef-project's examples/minimal, with the parts of examples/shared it uses, all in one.

import ctypes
import enum
import functools
import sys
import threading
import weakref

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p
kernel32.GetCommandLineW.restype = ctypes.c_wchar_p

user32 = ctypes.WinDLL('user32')
user32.SetWindowTextW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p]

kStartupURL = 'https://www.google.com'

# These flags must match the Chromium values.
kProcessType = 'type'
kRendererProcess = 'renderer'


# Process types that may have different CefApp instances.
class ProcessType(enum.Enum):
    PROCESS_TYPE_BROWSER = enum.auto()
    PROCESS_TYPE_RENDERER = enum.auto()
    PROCESS_TYPE_OTHER = enum.auto()


# Create a new CommandLine object for use before CEF initialization.
def CreateCommandLine(main_args: cef.CefMainArgs) -> cef.CefCommandLine:
    command_line = cef.CefCommandLine.CreateCommandLine()
    command_line.InitFromString(kernel32.GetCommandLineW())
    return command_line


# Determine the process type based on command-line arguments.
def GetProcessType(command_line: cef.CefCommandLine) -> ProcessType:
    # The command-line flag won't be specified for the browser process.
    if not command_line.HasSwitch(kProcessType):
        return ProcessType.PROCESS_TYPE_BROWSER

    process_type = command_line.GetSwitchValue(kProcessType)
    if process_type == kRendererProcess:
        return ProcessType.PROCESS_TYPE_RENDERER

    return ProcessType.PROCESS_TYPE_OTHER


# base::ThreadChecker, bound to the thread that creates it.
class ThreadChecker:
    def __init__(self) -> None:
        self.thread = threading.get_ident()

    def CalledOnValidThread(self) -> bool:
        return threading.get_ident() == self.thread


g_manager: 'weakref.ref[ClientManager] | None' = None


# Manages multiple CefBrowser instances. All methods must be called on the
# main application thread (browser process UI thread).
class ClientManager:
    def __init__(self) -> None:
        global g_manager

        self.thread_checker = ThreadChecker()
        self.is_closing = False

        # List of existing browsers.
        self.browser_list: list[cef.CefBrowser] = []

        g_manager = weakref.ref(self)

    def __del__(self) -> None:
        global g_manager

        assert self.thread_checker.CalledOnValidThread()
        assert not self.browser_list
        g_manager = None

    # Returns the singleton instance of this object.
    @staticmethod
    def GetInstance() -> 'ClientManager':
        assert cef.CefCurrentlyOn(cef.TID_UI)
        manager = g_manager() if g_manager else None
        assert manager
        return manager

    # Called from CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        assert self.thread_checker.CalledOnValidThread()

        # Add to the list of existing browsers.
        self.browser_list.append(browser)

    def DoClose(self, browser: cef.CefBrowser) -> None:
        assert self.thread_checker.CalledOnValidThread()

        if len(self.browser_list) == 1:
            # The last browser window is closing.
            self.is_closing = True

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        assert self.thread_checker.CalledOnValidThread()

        # Remove from the list of existing browsers.
        for item in self.browser_list:
            if item.IsSame(browser):
                self.browser_list.remove(item)
                break

        if not self.browser_list:
            # All browser windows have closed. Quit the application message loop.
            cef.CefQuitMessageLoop()

    # Request that all existing browser windows close.
    def CloseAllBrowsers(self, force_close: bool) -> None:
        assert self.thread_checker.CalledOnValidThread()

        if not self.browser_list:
            return

        for browser in self.browser_list:
            browser.GetHost().CloseBrowser(force_close)

    # Returns true if the last browser instance is closing.
    def IsClosing(self) -> bool:
        assert self.thread_checker.CalledOnValidThread()

        return self.is_closing


# Called from CefDisplayHandler methods:
def OnTitleChange(browser: cef.CefBrowser, title: str) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    if browser_view := cef.CefBrowserView.GetForBrowser(browser):
        # Set the title of the window using the Views framework.
        if window := browser_view.GetWindow():
            window.SetTitle(title)
    else:
        # Set the title of the window using platform APIs.
        PlatformTitleChange(browser, title)


# Called from CefLifeSpanHandler methods:
def OnAfterCreated(browser: cef.CefBrowser) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    # Add to the list of existing browsers.
    ClientManager.GetInstance().OnAfterCreated(browser)


def DoClose(browser: cef.CefBrowser) -> bool:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    # Closing the main window requires special handling. See the DoClose()
    # documentation in the CEF header for a detailed destription of this
    # process.
    ClientManager.GetInstance().DoClose(browser)

    # Allow the close. For windowed browsers this will result in the OS close
    # event being sent.
    return False


def OnBeforeClose(browser: cef.CefBrowser) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    # Remove from the list of existing browsers.
    ClientManager.GetInstance().OnBeforeClose(browser)


# Platform-specific implementation.
def PlatformTitleChange(browser: cef.CefBrowser, title: str) -> None:
    hwnd = browser.GetHost().GetWindowHandle()
    user32.SetWindowTextW(hwnd, title)


# Returns true if use of the Views framework is enabled. Otherwise, a native
# parent window will be used.
@functools.cache
def IsViewsEnabled() -> bool:
    # Views is enabled by default, unless `--use-native` is specified.
    return not cef.CefCommandLine.GetGlobalCommandLine().HasSwitch('use-native')


# Returns true if Alloy style is enabled. Otherwise, Chrome style will be used.
@functools.cache
def IsAlloyStyleEnabled() -> bool:
    # Chrome style is enabled by default, unless `--use-alloy-style` is
    # specified.
    return cef.CefCommandLine.GetGlobalCommandLine().HasSwitch('use-alloy-style')


# When using the Views framework this object provides the delegate
# implementation for the CefWindow that hosts the Views-based browser.
class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView, runtime_style: cef.cef_runtime_style_t) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view
        self.runtime_style = runtime_style

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        # Add the browser view and show the window.
        window.AddChildView(self.browser_view)
        window.Show()

        # Give keyboard focus to the browser view.
        if self.browser_view:
            self.browser_view.RequestFocus()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def CanClose(self, window: cef.CefWindow) -> bool:
        # Allow the window to close if the browser says it's OK.
        browser = self.browser_view.GetBrowser() if self.browser_view else None
        if browser:
            return browser.GetHost().TryCloseBrowser()
        return True

    def GetPreferredSize(self, view: cef.CefView) -> cef.CefSize:
        # Preferred window size.
        return cef.CefSize(800, 600)

    def GetMinimumSize(self, view: cef.CefView) -> cef.CefSize:
        # Minimum window size.
        return cef.CefSize(200, 100)

    def GetWindowRuntimeStyle(self) -> cef.cef_runtime_style_t:
        return self.runtime_style


class BrowserViewDelegate(cef.CefBrowserViewDelegate):
    def __init__(self, runtime_style: cef.cef_runtime_style_t) -> None:
        super().__init__()

        self.runtime_style = runtime_style

    def OnPopupBrowserViewCreated(
        self, browser_view: cef.CefBrowserView, popup_browser_view: cef.CefBrowserView, is_devtools: bool
    ) -> bool:
        # Create a new top-level Window for the popup. It will show itself after
        # creation.
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(popup_browser_view, self.runtime_style))

        # We created the Window.
        return True

    def GetBrowserRuntimeStyle(self) -> cef.cef_runtime_style_t:
        return self.runtime_style


# Helper for creating a new CefBrowser instance. Usually called from the
# CefBrowserProcessHandler::OnContextInitialized method. Respects the
# "--use-views" command-line flag if specified. Must be called on the browser
# process UI thread.
def CreateBrowser(client: cef.CefClient, startup_url: str, settings: cef.CefBrowserSettings) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    runtime_style = cef.CEF_RUNTIME_STYLE_ALLOY if IsAlloyStyleEnabled() else cef.CEF_RUNTIME_STYLE_DEFAULT

    # Create the browser using the Views framework if "--use-views"  or
    # "--enable-chrome-runtime" is specified via the command-line. Otherwise,
    # create the browser using the native platform framework.
    if IsViewsEnabled():
        # Create the BrowserView.
        browser_view = cef.CefBrowserView.CreateBrowserView(
            client, startup_url, settings, None, None, BrowserViewDelegate(runtime_style)
        )

        # Create the Window. It will show itself after creation.
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view, runtime_style))
    else:
        # Information used when creating the native window.
        window_info = cef.CefWindowInfo()

        # On Windows we need to specify certain flags that will be passed to
        # CreateWindowEx().
        window_info.SetAsPopup(None, 'examples')

        # Alloy style will create a basic native window. Chrome style will create a
        # fully styled Chrome UI window.
        window_info.runtime_style = runtime_style

        # Create the browser window.
        cef.CefBrowserHost.CreateBrowser(window_info, client, startup_url, settings, None, None)


# Minimal implementation of client handlers.
class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        # Call the default shared implementation.
        OnTitleChange(browser, title)

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        OnAfterCreated(browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # Call the default shared implementation.
        return DoClose(browser)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        OnBeforeClose(browser)


# Minimal implementation of CefApp for the browser process.
class BrowserApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    # CefApp methods:
    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnBeforeCommandLineProcessing(self, process_type: str, command_line: cef.CefCommandLine) -> None:
        # Command-line flags can be modified in this callback.
        # |process_type| is empty for the browser process. Nothing to modify on
        # Windows, only macOS disables its keychain prompt here.
        pass

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        # Create the browser window.
        CreateBrowser(Client(), kStartupURL, cef.CefBrowserSettings())


# Called in the main browser process to create the CefApp for that process.
def CreateBrowserProcessApp() -> cef.CefApp | None:
    return BrowserApp()


# Called in the renderer sub-process to create the CefApp for that process.
def CreateRendererProcessApp() -> cef.CefApp | None:
    return None


# Called in other sub-processes to create the CefApp for that process.
def CreateOtherProcessApp() -> cef.CefApp | None:
    return None


# Entry point function for all processes.
def main() -> int:
    # Provide CEF with command-line arguments.
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))

    # Create a temporary CommandLine object.
    command_line = CreateCommandLine(main_args)

    # Create a CefApp of the correct process type.
    match GetProcessType(command_line):
        case ProcessType.PROCESS_TYPE_BROWSER:
            app = CreateBrowserProcessApp()
        case ProcessType.PROCESS_TYPE_RENDERER:
            app = CreateRendererProcessApp()
        case ProcessType.PROCESS_TYPE_OTHER:
            app = CreateOtherProcessApp()

    # CEF applications have multiple sub-processes (render, plugin, GPU, etc)
    # that share the same executable. This function checks the command-line and,
    # if this is a sub-process, executes the appropriate logic.
    exit_code = cef.CefExecuteProcess(main_args, app, None)
    if exit_code >= 0:
        # The sub-process has completed so return here.
        return exit_code

    # Create the singleton manager instance.
    manager = ClientManager()

    # Specify CEF global settings here.
    settings = cef.CefSettings()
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


if __name__ == '__main__':
    sys.exit(main())
