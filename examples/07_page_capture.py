# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Saves a web page as a full-length PNG and as a PDF, from the command line.
# The browser is driven through the Chrome DevTools protocol, the same one
# Puppeteer and Playwright speak, without any DevTools window: Python sends JSON
# messages and an observer gets the answers. The viewport is emulated, so a
# phone layout is one switch away. The PDF comes from CEF's own PrintToPDF.
#
#     python 07_page_capture.py https://www.python.org
#     python 07_page_capture.py https://www.python.org --width=390 --height=844 --mobile

import base64
import ctypes
import itertools
import json
import sys
import urllib.parse
from collections.abc import Callable
from pathlib import Path

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p
kernel32.GetCommandLineW.restype = ctypes.c_wchar_p

# Chromium can't render a texture taller than this.
kMaxHeight = 16384

DevToolsResult = Callable[[bool, dict[str, object]], None]


class Client(cef.CefClient, cef.CefLifeSpanHandler, cef.CefLoadHandler, cef.CefDevToolsMessageObserver):
    def __init__(self, url: str, output: str, width: int, height: int, mobile: bool) -> None:
        cef.CefClient.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefLoadHandler.__init__(self)
        cef.CefDevToolsMessageObserver.__init__(self)

        self.url = url
        self.output = output
        self.viewport = {'width': width, 'height': height, 'deviceScaleFactor': 1, 'mobile': mobile}

        self.browser: cef.CefBrowser | None = None
        self.registration: cef.CefRegistration | None = None
        self.loading = False
        self.exit_code = 1

        # What to do with the result of each DevTools method sent, by message id.
        self.message_ids = itertools.count(1)
        self.pending: dict[int, DevToolsResult] = {}

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    # Sends a DevTools method, see https://chromedevtools.github.io/devtools-protocol/.
    def Send(self, method: str, params: dict[str, object], on_result: DevToolsResult) -> None:
        assert self.browser
        message_id = next(self.message_ids)
        self.pending[message_id] = on_result
        message = json.dumps({'id': message_id, 'method': method, 'params': params}).encode()
        self.browser.GetHost().SendDevToolsMessage(message, len(message))

    # CefDevToolsMessageObserver methods:
    def OnDevToolsMethodResult(
        self, browser: cef.CefBrowser, message_id: int, success: bool, result: memoryview | None, result_size: int
    ) -> None:
        if on_result := self.pending.pop(message_id, None):
            on_result(success, json.loads(bytes(result)) if result else {})

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser = browser

        # The observer stays registered for as long as this is kept.
        self.registration = browser.GetHost().AddDevToolsMessageObserver(self)

        # Lay pages out for the emulated screen, then load the one to capture.
        # This runs while AddChildView() is still creating the browser, a DevTools
        # message sent from here crashes CEF, so it goes out on the next task.
        cef.CefPostTask(cef.TID_UI, lambda: self.Send('Emulation.setDeviceMetricsOverride', self.viewport, self.OnViewport))

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        self.registration = None
        self.browser = None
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
        if frame.IsMain() and self.loading and errorCode != cef.ERR_ABORTED:
            print(f'{failedUrl}: {errorText}', file=sys.stderr)
            self.loading = False
            self.Close()

    def OnLoadingStateChange(self, browser: cef.CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool) -> None:
        if not isLoading and self.loading:
            self.loading = False

            # Give late layout and web fonts a moment.
            cef.CefPostDelayedTask(cef.TID_UI, self.Capture, 1000)

    def OnViewport(self, success: bool, result: dict[str, object]) -> None:
        if self.browser and (frame := self.browser.GetMainFrame()):
            self.loading = True
            frame.LoadURL(self.url)

    def Capture(self) -> None:
        self.Send('Page.getLayoutMetrics', {}, self.OnLayoutMetrics)

    def OnLayoutMetrics(self, success: bool, result: dict[str, object]) -> None:
        size = result.get('cssContentSize', {})
        assert isinstance(size, dict)
        clip = {
            'x': 0,
            'y': 0,
            'width': self.viewport['width'],
            'height': min(int(size.get('height', self.viewport['height'])), kMaxHeight),
            'scale': 1,
        }
        self.Send(
            'Page.captureScreenshot', {'format': 'png', 'clip': clip, 'captureBeyondViewport': True}, self.OnScreenshot
        )

    def OnScreenshot(self, success: bool, result: dict[str, object]) -> None:
        if success and isinstance(data := result.get('data'), str):
            path = Path(f'{self.output}.png')
            path.write_bytes(base64.b64decode(data))
            print(path)
        else:
            print(f'Page.captureScreenshot failed: {result}', file=sys.stderr)

        assert self.browser
        settings = cef.CefPdfPrintSettings()
        settings.print_background = 1
        self.browser.GetHost().PrintToPDF(f'{self.output}.pdf', settings, PdfPrintCallback(self))

    def OnPdfPrinted(self, path: str, ok: bool) -> None:
        if ok:
            print(path)
            self.exit_code = 0
        else:
            print('PrintToPDF failed', file=sys.stderr)
        self.Close()

    def Close(self) -> None:
        if self.browser:
            self.browser.GetHost().CloseBrowser(True)


class PdfPrintCallback(cef.CefPdfPrintCallback):
    def __init__(self, client: Client) -> None:
        super().__init__()

        self.client = client

    def OnPdfPrintFinished(self, path: str, ok: bool) -> None:
        self.client.OnPdfPrinted(path, ok)


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    # Pages only render while their window is shown.
    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)
        window.Show()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def GetPreferredSize(self, view: cef.CefView) -> cef.CefSize:
        return cef.CefSize(1024, 768)


class App(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self, client: Client) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

        self.client = client

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        browser_view = cef.CefBrowserView.CreateBrowserView(
            self.client, 'about:blank', cef.CefBrowserSettings(), None, None, None
        )
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))


def main() -> int:
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))

    exit_code = cef.CefExecuteProcess(main_args, None, None)
    if exit_code >= 0:
        return exit_code

    # CEF's global one only exists once it's initialized.
    command_line = cef.CefCommandLine.CreateCommandLine()
    command_line.InitFromString(kernel32.GetCommandLineW())
    arguments = [argument for argument in sys.argv[1:] if not argument.startswith('-')]
    url = arguments[0] if arguments else 'https://www.python.org'
    output = command_line.GetSwitchValue('out') or urllib.parse.urlsplit(url).hostname or 'page'
    client = Client(
        url,
        output,
        int(command_line.GetSwitchValue('width') or 1280),
        int(command_line.GetSwitchValue('height') or 800),
        command_line.HasSwitch('mobile'),
    )

    settings = cef.CefSettings()
    settings.no_sandbox = True

    if not cef.CefInitialize(main_args, settings, App(client), None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return client.exit_code


if __name__ == '__main__':
    sys.exit(main())
