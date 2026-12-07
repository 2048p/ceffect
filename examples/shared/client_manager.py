# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import threading
import weakref

import cef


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
        assert g_manager

        manager = g_manager()

        assert manager

        return manager

    # Called from CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        assert self.thread_checker.CalledOnValidThread()

        # Add to the list of existing browsers.
        self.browser_list.append(browser)

    def DoClose(self, browser: cef.CefBrowser) -> None:
        assert self.thread_checker.CalledOnValidThread()

        if len(self.browser_list) != 1:
            return

        # The last browser window is closing.
        self.is_closing = True

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        assert self.thread_checker.CalledOnValidThread()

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

    # Request that all existing browser windows close.
    def CloseAllBrowsers(self, force_close: bool) -> None:
        assert self.thread_checker.CalledOnValidThread()

        for browser in self.browser_list:
            browser.GetHost().CloseBrowser(force_close)

    # Returns true if the last browser instance is closing.
    def IsClosing(self) -> bool:
        assert self.thread_checker.CalledOnValidThread()

        return self.is_closing
