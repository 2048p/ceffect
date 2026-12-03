# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A small file browser whose page calls Python functions and gets their results
# back, the way an Electron app talks to Node. Pages talk to the browser process
# through CEF's message router (window.cefQuery), each call is a JSON request
# that runs on a worker thread so CEF's UI thread never waits for Python.
# A persistent query lets Python push to the page too, here a clock.

import concurrent.futures
import ctypes
import json
import os
import platform
import sys
import time
from collections.abc import Callable
from pathlib import Path

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

# What the page can call, by name.
EXPOSED: dict[str, Callable[..., object]] = {}


def expose(function: Callable[..., object]) -> Callable[..., object]:
    EXPOSED[function.__name__] = function
    return function


@expose
def system_info() -> dict[str, str]:
    return {'python': platform.python_version(), 'system': platform.platform(), 'home': str(Path.home())}


@expose
def list_directory(path: str) -> dict[str, object]:
    folder = Path(path).resolve()
    entries = []
    with os.scandir(folder) as iterator:
        for entry in iterator:
            try:
                is_dir = entry.is_dir()
                size = 0 if is_dir else entry.stat().st_size
            except OSError:
                continue
            entries.append({'name': entry.name, 'is_dir': is_dir, 'size': size})
    entries.sort(key=lambda entry: (not entry['is_dir'], str(entry['name']).lower()))
    return {'path': str(folder), 'parent': str(folder.parent), 'entries': entries}


@expose
def read_text(path: str) -> str:
    with open(path, encoding='utf-8', errors='replace') as file:
        return file.read(20000)


def GetDataURI(data: str, mime_type: str) -> str:
    encoded = data.encode()
    return 'data:' + mime_type + ';base64,' + cef.CefURIEncode(cef.CefBase64Encode(encoded, len(encoded)), False)


class QueryHandler(cef.CefMessageRouterBrowserSide.Handler):
    def __init__(self) -> None:
        super().__init__()

        self.executor = concurrent.futures.ThreadPoolExecutor(4)

        # Persistent queries that get the time every second, by query id.
        self.clocks: dict[int, cef.CefMessageRouterBrowserSide.Callback] = {}

    def OnQuery(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        query_id: int,
        request: str | cef.CefBinaryBuffer,
        persistent: bool,
        callback: cef.CefMessageRouterBrowserSide.Callback,
    ) -> bool:
        if not isinstance(request, str):
            return False

        query = json.loads(request)
        name, args = query['name'], query.get('args', [])

        if name == 'clock' and persistent:
            self.clocks[query_id] = callback
            self.Tick(query_id)
            return True

        if name not in EXPOSED:
            return False

        # Callback methods can be executed on any browser process thread.
        def Run() -> None:
            try:
                callback.Success(json.dumps(EXPOSED[name](*args)))
            except Exception as error:
                callback.Failure(1, f'{type(error).__name__}: {error}')

        self.executor.submit(Run)
        return True

    def OnQueryCanceled(self, browser: cef.CefBrowser, frame: cef.CefFrame, query_id: int) -> None:
        # The page went away or canceled it, its callback can't be used anymore.
        self.clocks.pop(query_id, None)

    def Tick(self, query_id: int) -> None:
        if callback := self.clocks.get(query_id):
            callback.Success(json.dumps(time.strftime('%H:%M:%S')))
            cef.CefPostDelayedTask(cef.TID_UI, lambda: self.Tick(query_id), 1000)


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefRequestHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefRequestHandler.__init__(self)

        self.handler = QueryHandler()
        self.message_router: cef.CefMessageRouterBrowserSide | None = cef.CefMessageRouterBrowserSide.Create(
            cef.CefMessageRouterConfig()
        )
        self.message_router.AddHandler(self.handler, False)

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetRequestHandler(self) -> cef.CefRequestHandler:
        return self

    # The router has to see these to know what happens to the pages it serves.
    def OnProcessMessageReceived(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        source_process: cef.cef_process_id_t,
        message: cef.CefProcessMessage,
    ) -> bool:
        return bool(self.message_router) and self.message_router.OnProcessMessageReceived(
            browser, frame, source_process, message
        )

    def OnBeforeBrowse(
        self, browser: cef.CefBrowser, frame: cef.CefFrame, request: cef.CefRequest, user_gesture: bool, is_redirect: bool
    ) -> bool:
        if self.message_router:
            self.message_router.OnBeforeBrowse(browser, frame)
        return False

    def OnRenderProcessTerminated(
        self, browser: cef.CefBrowser, status: cef.cef_termination_status_t, error_code: int, error_string: str
    ) -> None:
        if self.message_router:
            self.message_router.OnRenderProcessTerminated(browser)

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        if browser_view := cef.CefBrowserView.GetForBrowser(browser):
            if window := browser_view.GetWindow():
                window.SetTitle(title)

