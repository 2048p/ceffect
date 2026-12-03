# Port of CEF's tests/cefsimple, all of its files in one.
#
# Copyright (c) 2013 The Chromium Embedded Framework Authors. All rights
# reserved. Use of this source code is governed by a BSD-style license that
# can be found in the LICENSE file.

import ctypes
import functools
import sys

import cef

g_instance: 'SimpleHandler | None' = None


def GetDataURI(data: str, mime_type: str) -> str:
    # Returns a data: URI with the specified contents.
    return 'data:' + mime_type + ';base64,' + cef.CefURIEncode(cef.CefBase64Encode(data.encode()), False)


class SimpleHandler(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefLoadHandler):
    def __init__(self, is_alloy_style: bool) -> None:
        global g_instance

        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefLoadHandler.__init__(self)

        # True if this client is Alloy style, otherwise Chrome style.
        self.is_alloy_style = is_alloy_style

        # List of existing browser windows. Only accessed on the CEF UI thread.
        self.browser_list: list[cef.CefBrowser] = []

        self.is_closing = False

        assert g_instance is None
        g_instance = self

    # Provide access to the single global instance of this object.
    @staticmethod
    def GetInstance() -> 'SimpleHandler | None':
        return g_instance

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        if browser_view := cef.CefBrowserView.GetForBrowser(browser):
            # Set the title of the window using the Views framework.
            window = browser_view.GetWindow()
            if window:
                window.SetTitle(title)
        elif self.is_alloy_style:
            # Set the title of the window using platform APIs.
            self.PlatformTitleChange(browser, title)

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        # Sanity-check the configured runtime style.
        assert browser.GetHost().GetRuntimeStyle() == (
            cef.CEF_RUNTIME_STYLE_ALLOY if self.is_alloy_style else cef.CEF_RUNTIME_STYLE_CHROME
        )

        # Add to the list of existing browsers.
        self.browser_list.append(browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # Closing the main window requires special handling. See the DoClose()
        # documentation in the CEF header for a detailed destription of this
        # process.
        if len(self.browser_list) == 1:
            # Set a flag to indicate that the window close should be allowed.
            self.is_closing = True

        # Allow the close. For windowed browsers this will result in the OS close
        # event being sent.
        return False

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Remove from the list of existing browsers.
        for item in self.browser_list:
            if item.IsSame(browser):
                self.browser_list.remove(item)
                break

        if not self.browser_list:
            # All browser windows have closed. Quit the application message loop.
            cef.CefQuitMessageLoop()

    # CefLoadHandler methods:
    def OnLoadError(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        errorCode: cef.CefLoadHandler.ErrorCode,
        errorText: str,
        failedUrl: str,
    ) -> None:
        # Allow Chrome to show the error page.
        if not self.is_alloy_style:
            return

        # Don't display an error for downloaded files.
        if errorCode == cef.ERR_ABORTED:
            return

        # Display a load error message using a data: URI.
        html = (
            '<html><body bgcolor="white">'
            f'<h2>Failed to load URL {failedUrl} with error {errorText} ({int(errorCode)}).</h2></body></html>'
        )

        frame.LoadURL(GetDataURI(html, 'text/html'))

    def ShowMainWindow(self) -> None:
        if not cef.CefCurrentlyOn(cef.TID_UI):
            # Execute on the UI thread.
            cef.CefPostTask(cef.TID_UI, self.ShowMainWindow)
            return

        if not self.browser_list:
            return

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
