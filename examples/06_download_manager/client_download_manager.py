# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import json
import subprocess
from pathlib import Path

import cef

from .message_strings import kCommandMessage


def GetDownloadDirectory() -> Path:
    folder = cef.CefCommandLine.GetGlobalCommandLine().GetSwitchValue('download-dir')
    return Path(folder) if folder else Path.home() / 'Downloads'


def UniquePath(folder: Path, name: str) -> Path:
    # file.zip, file (1).zip, file (2).zip...
    path = folder / name
    number = 1
    while path.exists():
        path = folder / f'{Path(name).stem} ({number}){Path(name).suffix}'
        number += 1
    return path


def Status(item: cef.CefDownloadItem) -> str:
    if item.IsComplete():
        return 'complete'
    if item.IsCanceled():
        return 'canceled'
    if item.IsInterrupted():
        return 'interrupted'
    if item.IsPaused():
        return 'paused'
    return 'downloading'


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefDownloadHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefDownloadHandler.__init__(self)

        self.folder = GetDownloadDirectory()
        self.browser: cef.CefBrowser | None = None

        # Downloads still going can be paused, resumed or canceled through these.
        self.callbacks: dict[int, cef.CefDownloadItemCallback] = {}
        self.paths: dict[int, str] = {}

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetDownloadHandler(self) -> cef.CefDownloadHandler:
        return self

    # Commands from the page.
    def OnProcessMessageReceived(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        source_process: cef.cef_process_id_t,
        message: cef.CefProcessMessage,
    ) -> bool:
        arguments = message.GetArgumentList()
        if message.GetName() != kCommandMessage or not arguments:
            return False

        command = json.loads(arguments.GetString(0))
        action, id = command['action'], command.get('id')

        if action == 'download':
            browser.GetHost().StartDownload(command['url'])
        elif action == 'folder':
            subprocess.Popen(['explorer', str(self.folder)])
        elif action == 'show' and id in self.paths:
            subprocess.Popen(['explorer', '/select,', self.paths[id]])
        elif (callback := self.callbacks.get(id)) and action in ('pause', 'resume', 'cancel'):
            getattr(callback, action.capitalize())()
        return True

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        if browser_view := cef.CefBrowserView.GetForBrowser(browser):
            if window := browser_view.GetWindow():
                window.SetTitle(title)

    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser = browser

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Unfinished downloads are canceled with the browser.
        self.browser = None
        self.callbacks.clear()
        cef.CefQuitMessageLoop()

    # CefDownloadHandler methods:
    def OnBeforeDownload(
        self,
        browser: cef.CefBrowser,
        download_item: cef.CefDownloadItem,
        suggested_name: str,
        callback: cef.CefBeforeDownloadCallback,
    ) -> bool:
        self.folder.mkdir(parents=True, exist_ok=True)
        callback.Continue(str(UniquePath(self.folder, suggested_name)), False)
        return True

    def OnDownloadUpdated(
        self, browser: cef.CefBrowser, download_item: cef.CefDownloadItem, callback: cef.CefDownloadItemCallback
    ) -> None:
        id = download_item.GetId()
        status = Status(download_item)

        if status in ('downloading', 'paused'):
            self.callbacks[id] = callback
        else:
            self.callbacks.pop(id, None)

        if path := download_item.GetFullPath():
            self.paths[id] = path

        state = {
            'id': id,
            'name': Path(path).name if path else download_item.GetSuggestedFileName(),
            'url': download_item.GetURL(),
            'received': download_item.GetReceivedBytes(),
            'total': download_item.GetTotalBytes(),
            'percent': download_item.GetPercentComplete(),
            'speed': download_item.GetCurrentSpeed(),
            'status': status,
        }
        print(f'{state["name"]}: {status} {state["received"]}/{state["total"]}', flush=True)

        if frame := browser.GetMainFrame():
            frame.ExecuteJavaScript(f'update({json.dumps(state)})', '', 0)
