# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import base64
import itertools
import json
import sys
from collections.abc import Callable
from pathlib import Path

import cef

DevToolsResult = Callable[[bool, dict[str, object]], None]


class Client(
    cef.CefClient, cef.CefLifeSpanHandler, cef.CefLoadHandler, cef.CefDevToolsMessageObserver
):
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
        message_bytes = json.dumps({'id': message_id, 'method': method, 'params': params}).encode()

        self.browser.GetHost().SendDevToolsMessage(message_bytes, len(message_bytes))

    # CefDevToolsMessageObserver methods:
    def OnDevToolsMethodResult(
        self,
        browser: cef.CefBrowser,
        message_id: int,
        success: bool,
        result: memoryview | None,
        result_size: int,
    ) -> None:
        on_result = self.pending.pop(message_id, None)

        if not on_result:
            return

        on_result(success, json.loads(bytes(result)) if result else {})

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser = browser

        # The observer stays registered for as long as this is kept.
        self.registration = browser.GetHost().AddDevToolsMessageObserver(self)

        # Lay pages out for the emulated screen, then load the one to capture.
        # This runs while AddChildView() is still creating the browser, a DevTools
        # message sent from here crashes CEF, so it goes out on the next task.
        cef.CefPostTask(
            cef.TID_UI,
            lambda: self.Send('Emulation.setDeviceMetricsOverride', self.viewport, self.OnViewport),
        )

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
        if not frame.IsMain():
            return

        if not self.loading:
            return

        if errorCode == cef.ERR_ABORTED:
            return

        print(f'{failedUrl}: {errorText}', file=sys.stderr)

        self.loading = False

        self.Close()

    def OnLoadingStateChange(
        self, browser: cef.CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool
    ) -> None:
        if isLoading:
            return

        if not self.loading:
            return

        self.loading = False

        # Give late layout and web fonts a moment.
        cef.CefPostDelayedTask(cef.TID_UI, self.Capture, 1000)

    def OnViewport(self, success: bool, result: dict[str, object]) -> None:
        if not self.browser:
            return

        frame = self.browser.GetMainFrame()

        if not frame:
            return

        self.loading = True

        frame.LoadURL(self.url)

    def Capture(self) -> None:
        self.Send('Page.getLayoutMetrics', {}, self.OnLayoutMetrics)

    def OnLayoutMetrics(self, success: bool, result: dict[str, object]) -> None:
        content_size = result.get('cssContentSize', {})

        assert isinstance(content_size, dict)
        self.Send(
            'Page.captureScreenshot',
            {
                'format': 'png',
                'clip': {
                    'x': 0,
                    'y': 0,
                    'width': self.viewport['width'],
                    # Chromium can't render a texture taller than this.
                    'height': min(int(content_size.get('height', self.viewport['height'])), 16384),
                    'scale': 1,
                },
                'captureBeyondViewport': True,
            },
            self.OnScreenshot,
        )

    def OnScreenshot(self, success: bool, result: dict[str, object]) -> None:
        self.SaveScreenshot(success, result)

        assert self.browser

        pdf_settings = cef.CefPdfPrintSettings()

        pdf_settings.print_background = 1

        self.browser.GetHost().PrintToPDF(
            f'{self.output}.pdf', pdf_settings, PdfPrintCallback(self)
        )

    def SaveScreenshot(self, success: bool, result: dict[str, object]) -> None:
        if not success:
            print(f'Page.captureScreenshot failed: {result}', file=sys.stderr)
            return

        png_base64 = result.get('data')

        if not isinstance(png_base64, str):
            print(f'Page.captureScreenshot failed: {result}', file=sys.stderr)
            return

        png_path = Path(f'{self.output}.png')

        png_path.write_bytes(base64.b64decode(png_base64))
        print(png_path)

    def OnPdfPrinted(self, path: str, ok: bool) -> None:
        if not ok:
            print('PrintToPDF failed', file=sys.stderr)
            self.Close()
            return

        print(path)

        self.exit_code = 0

        self.Close()

    def Close(self) -> None:
        if not self.browser:
            return

        self.browser.GetHost().CloseBrowser(True)


class PdfPrintCallback(cef.CefPdfPrintCallback):
    def __init__(self, client: Client) -> None:
        super().__init__()

        self.client = client

    def OnPdfPrintFinished(self, path: str, ok: bool) -> None:
        self.client.OnPdfPrinted(path, ok)
