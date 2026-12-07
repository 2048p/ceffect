# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

import cef
from examples.shared.client_util import IsAlloyStyleEnabled, IsViewsEnabled


# When using the Views framework this object provides the delegate
# implementation for the CefWindow that hosts the Views-based browser.
class WindowDelegate(cef.CefWindowDelegate):
    def __init__(
        self, browser_view: cef.CefBrowserView, runtime_style: cef.cef_runtime_style_t
    ) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view
        self.runtime_style = runtime_style

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        # Add the browser view and show the window.
        window.AddChildView(self.browser_view)
        window.Show()

        # Give keyboard focus to the browser view.
        if not self.browser_view:
            return

        self.browser_view.RequestFocus()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def CanClose(self, window: cef.CefWindow) -> bool:
        # Allow the window to close if the browser says it's OK.
        if not self.browser_view:
            return True

        browser = self.browser_view.GetBrowser()

        if not browser:
            return True

        return browser.GetHost().TryCloseBrowser()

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
        self,
        browser_view: cef.CefBrowserView,
        popup_browser_view: cef.CefBrowserView,
        is_devtools: bool,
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
def CreateBrowser(
    client: cef.CefClient, startup_url: str, settings: cef.CefBrowserSettings
) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    runtime_style = (
        cef.CEF_RUNTIME_STYLE_ALLOY if IsAlloyStyleEnabled() else cef.CEF_RUNTIME_STYLE_DEFAULT
    )

    # Create the browser using the Views framework if "--use-views"  or
    # "--enable-chrome-runtime" is specified via the command-line. Otherwise,
    # create the browser using the native platform framework.
    if IsViewsEnabled():
        # Create the Window. It will show itself after creation.
        cef.CefWindow.CreateTopLevelWindow(
            WindowDelegate(
                cef.CefBrowserView.CreateBrowserView(
                    client, startup_url, settings, None, None, BrowserViewDelegate(runtime_style)
                ),
                runtime_style,
            )
        )
        return

    # Information used when creating the native window.
    window_info = cef.CefWindowInfo()

    if sys.platform == 'win32':
        # On Windows we need to specify certain flags that will be passed to
        # CreateWindowEx().
        window_info.SetAsPopup(None, 'examples')

    # Alloy style will create a basic native window. Chrome style will create a
    # fully styled Chrome UI window.
    window_info.runtime_style = runtime_style

    # Create the browser window.
    cef.CefBrowserHost.CreateBrowser(window_info, client, startup_url, settings, None, None)
