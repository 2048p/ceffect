# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import json
import subprocess
from pathlib import Path

import cef

from .message_strings import kCommandMessage


def GetDownloadDirectory() -> Path:
    download_folder = cef.CefCommandLine.GetGlobalCommandLine().GetSwitchValue('download-dir')

    if not download_folder:
        return Path.home() / 'Downloads'

    return Path(download_folder)


def UniquePath(folder: Path, name: str) -> Path:
    # file.zip, file (1).zip, file (2).zip...
    unique_path = folder / name
    copy_number = 1

    while unique_path.exists():
        unique_path = folder / f'{Path(name).stem} ({copy_number}){Path(name).suffix}'
        copy_number += 1

    return unique_path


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
        if message.GetName() != kCommandMessage:
            return False

        message_arguments = message.GetArgumentList()

        if not message_arguments:
            return False

        command = json.loads(message_arguments.GetString(0))
        action, download_id = command['action'], command.get('id')

        if action == 'download':
            browser.GetHost().StartDownload(command['url'])
            return True

        if action == 'folder':
            subprocess.Popen(['explorer', str(self.folder)])
            return True

        if action == 'show' and download_id in self.paths:
            subprocess.Popen(['explorer', '/select,', self.paths[download_id]])
            return True

        callback = self.callbacks.get(download_id)

        if not callback:
            return True

        if action not in ('pause', 'resume', 'cancel'):
            return True

        getattr(callback, action.capitalize())()
        return True

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        browser_view = cef.CefBrowserView.GetForBrowser(browser)

        if not browser_view:
            return

        window = browser_view.GetWindow()

        if not window:
            return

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
        self,
        browser: cef.CefBrowser,
        download_item: cef.CefDownloadItem,
        callback: cef.CefDownloadItemCallback,
    ) -> None:
        download_id = download_item.GetId()
        status = Status(download_item)

        if status in ('downloading', 'paused'):
            self.callbacks[download_id] = callback
        else:
            self.callbacks.pop(download_id, None)

        full_path = download_item.GetFullPath()

        if full_path:
            self.paths[download_id] = full_path

        download_state = {
            'id': download_id,
            'name': Path(full_path).name if full_path else download_item.GetSuggestedFileName(),
            'url': download_item.GetURL(),
            'received': download_item.GetReceivedBytes(),
            'total': download_item.GetTotalBytes(),
            'percent': download_item.GetPercentComplete(),
            'speed': download_item.GetCurrentSpeed(),
            'status': status,
        }

        print(
            f'{download_state["name"]}: {status} '
            f'{download_state["received"]}/{download_state["total"]}',
            flush=True,
        )

        frame = browser.GetMainFrame()

        if not frame:
            return

        frame.ExecuteJavaScript(f'update({json.dumps(download_state)})', '', 0)
