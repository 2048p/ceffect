# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import concurrent.futures
import json
import os
import platform
import time
from collections.abc import Callable
from pathlib import Path

import cef

# What the page can call, by name.
EXPOSED: dict[str, Callable[..., object]] = {}


def expose(function: Callable[..., object]) -> Callable[..., object]:
    EXPOSED[function.__name__] = function

    return function


@expose
def system_info() -> dict[str, str]:
    return {
        'python': platform.python_version(),
        'system': platform.platform(),
        'home': str(Path.home()),
    }


@expose
def list_directory(path: str) -> dict[str, object]:
    folder = Path(path).resolve()
    child_entries = []

    with os.scandir(folder) as folder_iterator:
        for dir_entry in folder_iterator:
            try:
                is_dir = dir_entry.is_dir()
                byte_size = 0 if is_dir else dir_entry.stat().st_size
            except OSError:
                continue

            child_entries.append({'name': dir_entry.name, 'is_dir': is_dir, 'size': byte_size})

    child_entries.sort(
        key=lambda child_entry: (not child_entry['is_dir'], str(child_entry['name']).lower())
    )

    return {'path': str(folder), 'parent': str(folder.parent), 'entries': child_entries}


@expose
def read_text(path: str) -> str:
    with open(path, encoding='utf-8', errors='replace') as text_file:
        return text_file.read(20000)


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
        function_name, function_args = query['name'], query.get('args', [])

        if function_name == 'clock' and persistent:
            self.clocks[query_id] = callback

            self.Tick(query_id)
            return True

        if function_name not in EXPOSED:
            return False

        # Callback methods can be executed on any browser process thread.
        def Run() -> None:
            try:
                callback.Success(json.dumps(EXPOSED[function_name](*function_args)))
            except Exception as error:
                callback.Failure(1, f'{type(error).__name__}: {error}')

        self.executor.submit(Run)
        return True

    def OnQueryCanceled(self, browser: cef.CefBrowser, frame: cef.CefFrame, query_id: int) -> None:
        # The page went away or canceled it, its callback can't be used anymore.
        self.clocks.pop(query_id, None)

    def Tick(self, query_id: int) -> None:
        callback = self.clocks.get(query_id)

        if not callback:
            return

        callback.Success(json.dumps(time.strftime('%H:%M:%S')))
        cef.CefPostDelayedTask(cef.TID_UI, lambda: self.Tick(query_id), 1000)


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefRequestHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefRequestHandler.__init__(self)

        self.handler = QueryHandler()
        self.message_router: cef.CefMessageRouterBrowserSide | None = (
            cef.CefMessageRouterBrowserSide.Create(cef.CefMessageRouterConfig())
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
        if not self.message_router:
            return False

        return self.message_router.OnProcessMessageReceived(browser, frame, source_process, message)

    def OnBeforeBrowse(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        request: cef.CefRequest,
        user_gesture: bool,
        is_redirect: bool,
    ) -> bool:
        if not self.message_router:
            return False

        self.message_router.OnBeforeBrowse(browser, frame)
        return False

    def OnRenderProcessTerminated(
        self,
        browser: cef.CefBrowser,
        status: cef.cef_termination_status_t,
        error_code: int,
        error_string: str,
    ) -> None:
        if not self.message_router:
            return

        self.message_router.OnRenderProcessTerminated(browser)

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        browser_view = cef.CefBrowserView.GetForBrowser(browser)

        if not browser_view:
            return

        window = browser_view.GetWindow()

        if not window:
            return

        window.SetTitle(title)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        if self.message_router:
            self.message_router.OnBeforeClose(browser)
            self.message_router.RemoveHandler(self.handler)

            self.message_router = None

        # Let calls still running finish, their answers go nowhere.
        self.handler.executor.shutdown(cancel_futures=True)
        cef.CefQuitMessageLoop()
