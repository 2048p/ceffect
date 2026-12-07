# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import functools
import sys
import weakref

import cef

g_instance: 'weakref.ref[SimpleHandler] | None' = None


def GetDataURI(data: str, mime_type: str) -> str:
    # Returns a data: URI with the specified contents.
    encoded = data.encode()

    return (
        'data:'
        + mime_type
        + ';base64,'
        + cef.CefURIEncode(cef.CefBase64Encode(encoded, len(encoded)), False)
    )


class SimpleHandler(
    cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefLoadHandler
):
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

        assert not g_instance

        g_instance = weakref.ref(self)

    def __del__(self) -> None:
        global g_instance

        g_instance = None

    # Provide access to the single global instance of this object.
    @staticmethod
    def GetInstance() -> 'SimpleHandler | None':
        if not g_instance:
            return None

        return g_instance()

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        browser_view = cef.CefBrowserView.GetForBrowser(browser)

        if browser_view:
            # Set the title of the window using the Views framework.
            window = browser_view.GetWindow()

            if not window:
                return

            window.SetTitle(title)
            return

        if not self.is_alloy_style:
            return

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
        for existing_browser in self.browser_list:
            if not existing_browser.IsSame(browser):
                continue

            self.browser_list.remove(existing_browser)
            break

        if self.browser_list:
            return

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

        frame.LoadURL(
            GetDataURI(
                '<html><body bgcolor="white">'
                f'<h2>Failed to load URL {failedUrl} with error {errorText} ({int(errorCode)}).</h2></body></html>',
                'text/html',
            )
        )

    def ShowMainWindow(self) -> None:
        if not cef.CefCurrentlyOn(cef.TID_UI):
            # Execute on the UI thread.
            cef.CefPostTask(cef.TID_UI, self.ShowMainWindow)
            return

        if not self.browser_list:
            return

        main_browser = self.browser_list[0]
        browser_view = cef.CefBrowserView.GetForBrowser(main_browser)

        if browser_view:
            # Show the window using the Views framework.
            window = browser_view.GetWindow()

            if not window:
                return

            window.Show()
            return

        if not self.is_alloy_style:
            return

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
    if sys.platform == 'win32':
        from .simple_handler_win import PlatformTitleChange
    else:
        from .simple_handler_linux import PlatformTitleChange

    def PlatformShowWindow(self, browser: cef.CefBrowser) -> None:
        raise NotImplementedError
