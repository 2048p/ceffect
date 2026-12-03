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

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        if self.message_router:
            self.message_router.OnBeforeClose(browser)
            self.message_router.RemoveHandler(self.handler)
            self.message_router = None

        # Let calls still running finish, their answers go nowhere.
        self.handler.executor.shutdown(cancel_futures=True)
        cef.CefQuitMessageLoop()


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)
        window.CenterWindow(cef.CefSize(900, 600))
        window.Show()

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def CanClose(self, window: cef.CefWindow) -> bool:
        browser = self.browser_view.GetBrowser() if self.browser_view else None
        return browser.GetHost().TryCloseBrowser() if browser else True


# Every process runs this script, the browser process uses the first two parts,
# renderers the last one.
class App(cef.CefApp, cef.CefBrowserProcessHandler, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

        self.message_router: cef.CefMessageRouterRendererSide | None = None

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        browser_view = cef.CefBrowserView.CreateBrowserView(
            Client(), GetDataURI(HTML, 'text/html'), cef.CefBrowserSettings(), None, None, None
        )
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))

    # CefRenderProcessHandler methods, they give each page window.cefQuery:
    def OnWebKitInitialized(self) -> None:
        self.message_router = cef.CefMessageRouterRendererSide.Create(cef.CefMessageRouterConfig())

    def OnContextCreated(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        if self.message_router:
            self.message_router.OnContextCreated(browser, frame, context)

    def OnContextReleased(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        if self.message_router:
            self.message_router.OnContextReleased(browser, frame, context)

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
<title>Python file browser</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; height: 100vh; display: grid; grid-template-rows: auto 1fr auto; font: 14px system-ui; }
  header, footer { display: flex; gap: 8px; align-items: center; padding: 8px; background: #f3f3f3; }
  footer { justify-content: space-between; color: #555; font-size: 12px; }
  #path { flex: 1; font: inherit; padding: 4px 8px; }
  main { display: grid; grid-template-columns: 320px 1fr; min-height: 0; }
  ul { list-style: none; margin: 0; padding: 0; overflow: auto; border-right: 1px solid #ddd; }
  li { padding: 4px 10px; cursor: pointer; display: flex; justify-content: space-between; }
  li:hover { background: #e8f0fe; }
  li.dir { font-weight: 600; }
  li span:last-child { color: #888; }
  pre { margin: 0; padding: 10px; overflow: auto; white-space: pre-wrap; }
  .error { color: #c00; }
</style>
</head>
<body>
<header>
  <button id="up">Up</button>
  <input id="path" spellcheck="false">
  <button id="go">Open</button>
</header>
<main>
  <ul id="entries"></ul>
  <pre id="preview">Pick a file to see its first lines.</pre>
</main>
<footer><span id="system"></span><span id="clock"></span></footer>
<script>
// Calls a Python function exposed by the script, its result comes back as a promise.
function py(name, ...args) {
  return new Promise((resolve, reject) => window.cefQuery({
    request: JSON.stringify({name, args}),
    onSuccess: response => resolve(JSON.parse(response)),
    onFailure: (code, message) => reject(new Error(message)),
  }));
}

let parent = null;

async function open(path) {
  const preview = document.getElementById('preview');
  try {
    const listing = await py('list_directory', path);
    document.getElementById('path').value = listing.path;
    parent = listing.parent;
    const list = document.getElementById('entries');
    list.replaceChildren(...listing.entries.map(entry => {
      const item = document.createElement('li');
      item.className = entry.is_dir ? 'dir' : '';
      item.innerHTML = '<span></span><span></span>';
      item.firstChild.textContent = entry.name;
      item.lastChild.textContent = entry.is_dir ? '' : (entry.size / 1024).toFixed(1) + ' KB';
      const full = listing.path.replace(/\\\\$/, '') + '\\\\' + entry.name;
      item.onclick = () => entry.is_dir ? open(full) : show(full);
      return item;
    }));
  } catch (error) {
    preview.className = 'error';
    preview.textContent = error.message;
  }
}

async function show(path) {
  const preview = document.getElementById('preview');
  try {
    preview.textContent = await py('read_text', path);
    preview.className = '';
  } catch (error) {
    preview.className = 'error';
    preview.textContent = error.message;
  }
}

document.getElementById('up').onclick = () => parent && open(parent);
document.getElementById('go').onclick = () => open(document.getElementById('path').value);
document.getElementById('path').onkeydown = event => event.key === 'Enter' && open(event.target.value);

// Python keeps answering this one, once a second.
window.cefQuery({
  request: JSON.stringify({name: 'clock'}),
  persistent: true,
  onSuccess: response => document.getElementById('clock').textContent = JSON.parse(response),
  onFailure: () => {},
});

py('system_info').then(info => {
  document.getElementById('system').textContent = 'Python ' + info.python + ' on ' + info.system;
  open(info.home);
});
</script>
</body>
</html>
"""


if __name__ == '__main__':
    sys.exit(main())
