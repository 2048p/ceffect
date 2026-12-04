# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A download manager. Downloads go straight to a folder without asking, and the
# page lists them with their progress, speed and Pause, Resume, Cancel and Show
# buttons. Python starts downloads too, from any URL typed in.
#
# The page and Python talk with plain process messages this time: the renderer
# gives the page a function that sends one to the browser process, and Python
# answers by running JavaScript in the page.
#
#     python 06_download_manager.py --download-dir=C:\Temp

import ctypes
import json
import subprocess
import sys
from pathlib import Path

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

# Name of the process message the page sends, its only argument is JSON.
kCommandMessage = 'DownloadCommand'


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


# Gives the page sendToPython(object), in the renderer process.
class SendHandler(cef.CefV8Handler):
    def Execute(
        self,
        name: str,
        object: cef.CefV8Value,
        arguments: list[cef.CefV8Value],
        retval: cef.CefRefPtr[cef.CefV8Value],
        exception: cef.CefString,
    ) -> bool:
        context = cef.CefV8Context.GetCurrentContext()
        frame = context.GetFrame() if context else None
        message = cef.CefProcessMessage.Create(kCommandMessage)
        arguments_list = message.GetArgumentList() if message else None

        if len(arguments) != 1 or not arguments[0].IsString():
            exception.value = 'sendToPython() takes a JSON string'
        elif frame and message and arguments_list:
            arguments_list.SetString(0, arguments[0].GetStringValue())
            frame.SendProcessMessage(cef.PID_BROWSER, message)
        return True


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)
        window.CenterWindow(cef.CefSize(860, 560))
        window.Show()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def CanClose(self, window: cef.CefWindow) -> bool:
        browser = self.browser_view.GetBrowser() if self.browser_view else None
        return browser.GetHost().TryCloseBrowser() if browser else True


class App(cef.CefApp, cef.CefBrowserProcessHandler, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        html = HTML.replace('$FOLDER', json.dumps(str(GetDownloadDirectory()))).encode()
        url = 'data:text/html;base64,' + cef.CefURIEncode(cef.CefBase64Encode(html, len(html)), False)
        browser_view = cef.CefBrowserView.CreateBrowserView(Client(), url, cef.CefBrowserSettings(), None, None, None)
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))

    # CefRenderProcessHandler methods:
    def OnContextCreated(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        function = cef.CefV8Value.CreateFunction('sendToPython', SendHandler())
        if global_object := context.GetGlobal():
            global_object.SetValue('sendToPython', function, cef.V8_PROPERTY_ATTRIBUTE_READONLY)


def main() -> int:
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))
    app = App()

    exit_code = cef.CefExecuteProcess(main_args, app, None)
    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()
    settings.no_sandbox = True

    if not cef.CefInitialize(main_args, settings, app, None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return 0


HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Downloads</title>
<style>
  body { font: 14px system-ui; margin: 20px; }
  form { display: flex; gap: 8px; margin-bottom: 12px; }
  form input { flex: 1; font: inherit; padding: 4px 8px; }
  .samples a { margin-right: 14px; }
  table { width: 100%; border-collapse: collapse; margin-top: 16px; }
  td { padding: 6px 4px; border-top: 1px solid #eee; vertical-align: middle; }
  td.name { max-width: 260px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  progress { width: 160px; }
  .muted { color: #888; font-size: 12px; }
  #empty { color: #888; }
</style>
</head>
<body>
<form id="form">
  <input id="url" placeholder="https://..." spellcheck="false">
  <button>Download</button>
  <button type="button" id="folder">Open folder</button>
</form>
<div class="samples">Or a link on this page:
  <a href="https://www.python.org/static/img/python-logo.png" download>Python logo (15 KB)</a>
  <a href="https://www.python.org/ftp/python/3.13.1/python-3.13.1-embed-amd64.zip">Embeddable Python (10 MB)</a>
  <a href="https://www.python.org/ftp/python/3.13.1/Python-3.13.1.tar.xz">Python source (22 MB)</a>
</div>
<p class="muted">Saved to <span id="target"></span></p>
<table><tbody id="list"><tr id="empty"><td>Nothing downloaded yet.</td></tr></tbody></table>
<script>
const send = command => sendToPython(JSON.stringify(command));
const size = bytes => bytes < 1048576 ? (bytes / 1024).toFixed(0) + ' KB' : (bytes / 1048576).toFixed(1) + ' MB';

document.getElementById('target').textContent = $FOLDER;
document.getElementById('folder').onclick = () => send({action: 'folder'});
document.getElementById('form').onsubmit = event => {
  event.preventDefault();
  const url = document.getElementById('url').value.trim();
  if (url) send({action: 'download', url});
};

// Called by Python each time a download changes.
function update(state) {
  document.getElementById('empty')?.remove();
  let row = document.getElementById('download-' + state.id);
  if (!row) {
    row = document.getElementById('list').insertRow(0);
    row.id = 'download-' + state.id;
    row.innerHTML = '<td class="name"></td><td><progress max="100"></progress></td><td class="muted"></td><td></td>';
  }
  const [name, bar, info, actions] = row.cells;
  name.textContent = state.name;
  name.title = state.url;
  bar.firstChild.value = state.percent < 0 ? 0 : state.percent;
  info.textContent = state.status === 'downloading'
    ? size(state.received) + ' of ' + (state.total > 0 ? size(state.total) : '?') + ', ' + size(state.speed) + '/s'
    : state.status + (state.received ? ', ' + size(state.received) : '');

  const buttons = {downloading: ['pause', 'cancel'], paused: ['resume', 'cancel'], complete: ['show']}[state.status] || [];
  actions.replaceChildren(...buttons.map(action => {
    const button = document.createElement('button');
    button.textContent = action[0].toUpperCase() + action.slice(1);
    button.onclick = () => send({action, id: state.id});
    return button;
  }));
}
</script>
</body>
</html>
"""


if __name__ == '__main__':
    sys.exit(main())
