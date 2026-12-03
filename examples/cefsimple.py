# Port of CEF's tests/cefsimple, all of its files in one.
#
# Copyright (c) 2013 The Chromium Embedded Framework Authors. All rights
# reserved. Use of this source code is governed by a BSD-style license that
# can be found in the LICENSE file.

import ctypes
import functools
import sys

import cef


class SimpleHandler(cef.CefClient, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

        self.browser_list: list[cef.CefBrowser] = []

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser_list.append(browser)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        self.browser_list = [item for item in self.browser_list if not item.IsSame(browser)]

        if not self.browser_list:
            cef.CefQuitMessageLoop()


class SimpleApp(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        window_info = cef.CefWindowInfo()
        window_info.SetAsPopup(None, 'cefsimple')

        cef.CefBrowserHost.CreateBrowser(
            window_info, SimpleHandler(), 'https://www.google.com', cef.CefBrowserSettings(), None, None
        )


def main() -> int:
    main_args = cef.CefMainArgs()

    exit_code = cef.CefExecuteProcess(main_args, None, None)
    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()
    settings.no_sandbox = True
    settings.browser_subprocess_path = os.path.join(os.path.dirname(cef._cef.__file__), 'cef_subprocess.exe')

    app = SimpleApp()

    if not cef.CefInitialize(main_args, settings, app, None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()

    return 0


if __name__ == '__main__':
    sys.exit(main())
