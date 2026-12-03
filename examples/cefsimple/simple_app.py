# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


        main_browser = self.browser_list[0]

        if browser_view := cef.CefBrowserView.GetForBrowser(main_browser):
            # Show the window using the Views framework.
            if window := browser_view.GetWindow():
                window.Show()
        elif self.is_alloy_style:
            self.PlatformShowWindow(main_browser)

    # Request that all existing browser windows close.
    def CloseAllBrowsers(self, force_close: bool) -> None:
        if not cef.CefCurrentlyOn(cef.TID_UI):
            # Execute on the UI thread.
            cef.CefPostTask(cef.TID_UI, functools.partial(self.CloseAllBrowsers, force_close))
            return

        for browser in self.browser_list:
            browser.GetHost().CloseBrowser(force_close)

    def IsClosing(self) -> bool:
        return self.is_closing

    # Platform-specific implementation.
    def PlatformTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        hwnd = browser.GetHost().GetWindowHandle()
        if hwnd:
            ctypes.windll.user32.SetWindowTextW(ctypes.c_void_p(hwnd), title)

    def PlatformShowWindow(self, browser: cef.CefBrowser) -> None:
        raise NotImplementedError


# When using the Views framework this object provides the delegate
# implementation for the CefWindow that hosts the Views-based browser.
class SimpleWindowDelegate(cef.CefWindowDelegate):
    def __init__(
        self,
        browser_view: cef.CefBrowserView,
        runtime_style: cef.cef_runtime_style_t,
        initial_show_state: cef.cef_show_state_t,
    ) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view
        self.runtime_style = runtime_style
        self.initial_show_state = initial_show_state

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        # Add the browser view and show the window.
        window.AddChildView(self.browser_view)

        if self.initial_show_state != cef.CEF_SHOW_STATE_HIDDEN:
            window.Show()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def CanClose(self, window: cef.CefWindow) -> bool:
        # Allow the window to close if the browser says it's OK.
        browser = self.browser_view.GetBrowser() if self.browser_view else None
        if browser:
            return browser.GetHost().TryCloseBrowser()
        return True

    def GetPreferredSize(self, view: cef.CefView) -> cef.CefSize:
        return cef.CefSize(800, 600)

    def GetInitialShowState(self, window: cef.CefWindow) -> cef.cef_show_state_t:
        return self.initial_show_state

    def GetWindowRuntimeStyle(self) -> cef.cef_runtime_style_t:
        return self.runtime_style


class SimpleBrowserViewDelegate(cef.CefBrowserViewDelegate):
    def __init__(self, runtime_style: cef.cef_runtime_style_t) -> None:
        super().__init__()

        self.runtime_style = runtime_style

    def OnPopupBrowserViewCreated(
        self, browser_view: cef.CefBrowserView, popup_browser_view: cef.CefBrowserView, is_devtools: bool
    ) -> bool:
        # Create a new top-level Window for the popup. It will show itself after
        # creation.
        cef.CefWindow.CreateTopLevelWindow(
            SimpleWindowDelegate(popup_browser_view, self.runtime_style, cef.CEF_SHOW_STATE_NORMAL)
        )

        # We created the Window.
        return True

    def GetBrowserRuntimeStyle(self) -> cef.cef_runtime_style_t:
        return self.runtime_style


# Implement application-level callbacks for the browser process.
class SimpleApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    # CefApp methods:
    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        command_line = cef.CefCommandLine.GetGlobalCommandLine()

        # Check if Alloy style will be used.
        runtime_style = cef.CEF_RUNTIME_STYLE_DEFAULT
        use_alloy_style = command_line.HasSwitch('use-alloy-style')
        if use_alloy_style:
            runtime_style = cef.CEF_RUNTIME_STYLE_ALLOY

        # SimpleHandler implements browser-level callbacks.
        handler = SimpleHandler(use_alloy_style)

        # Specify CEF browser settings here.
        browser_settings = cef.CefBrowserSettings()

        # Check if a "--url=" value was provided via the command-line. If so, use
        # that instead of the default URL.
        url = command_line.GetSwitchValue('url')
        if not url:
            url = 'https://www.google.com'

        # Views is enabled by default (add `--use-native` to disable).
        use_views = not command_line.HasSwitch('use-native')

        # If using Views create the browser using the Views framework, otherwise
        # create the browser using the native platform framework.
        if use_views:
            # Create the BrowserView.
            browser_view = cef.CefBrowserView.CreateBrowserView(
                handler, url, browser_settings, None, None, SimpleBrowserViewDelegate(runtime_style)
            )

            # Optionally configure the initial show state.
            initial_show_state = cef.CEF_SHOW_STATE_NORMAL
            show_state_value = command_line.GetSwitchValue('initial-show-state')
            if show_state_value == 'minimized':
                initial_show_state = cef.CEF_SHOW_STATE_MINIMIZED
            elif show_state_value == 'maximized':
                initial_show_state = cef.CEF_SHOW_STATE_MAXIMIZED

            # Create the Window. It will show itself after creation.
            cef.CefWindow.CreateTopLevelWindow(SimpleWindowDelegate(browser_view, runtime_style, initial_show_state))
        else:
            # Information used when creating the native window.
            window_info = cef.CefWindowInfo()

            # On Windows we need to specify certain flags that will be passed to
            # CreateWindowEx().
            window_info.SetAsPopup(None, 'cefsimple')

            # Alloy style will create a basic native window. Chrome style will create a
            # fully styled Chrome UI window.
            window_info.runtime_style = runtime_style

            # Create the first browser window.
            cef.CefBrowserHost.CreateBrowser(window_info, handler, url, browser_settings, None, None)

    def GetDefaultClient(self) -> cef.CefClient | None:
        # Called when a new browser window is created via Chrome style UI.
        return SimpleHandler.GetInstance()


# Entry point function for all processes.
def main() -> int:
    # Provide CEF with command-line arguments.
    main_args = cef.CefMainArgs()

    # CEF applications have multiple sub-processes (render, GPU, etc) that share
    # the same executable. This function checks the command-line and, if this is
    # a sub-process, executes the appropriate logic.
    exit_code = cef.CefExecuteProcess(main_args, None, None)
    if exit_code >= 0:
        # The sub-process has completed so return here.
        return exit_code

    # Specify CEF global settings here.
    settings = cef.CefSettings()
    settings.no_sandbox = True

    # SimpleApp implements application-level callbacks for the browser process.
    # It will create the first browser instance in OnContextInitialized() after
    # CEF has initialized.
    app = SimpleApp()

    # Initialize the CEF browser process. May return false if initialization
    # fails or if early exit is desired (for example, due to process singleton
    # relaunch behavior).
    if not cef.CefInitialize(main_args, settings, app, None):
        return cef.CefGetExitCode()

    # Run the CEF message loop. This will block until CefQuitMessageLoop() is
    # called.
    cef.CefRunMessageLoop()

    # Shut down CEF.
    cef.CefShutdown()

    return 0


if __name__ == '__main__':
    sys.exit(main())
