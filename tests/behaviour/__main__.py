# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A CEF app that asks CEF real questions and writes its answers to the JSON file
# in CEFFECT_TEST_RESULTS, test_behaviour.py checks them.
#
#     python -m behaviour

import json
import os
import sys

import cef

results: dict[str, object] = {}

HTML = b'<title>ceffect</title><p>marker</p>'


def PAGE() -> str:
    return 'data:text/html;base64,' + cef.CefURIEncode(cef.CefBase64Encode(HTML, len(HTML)), False)


def Record(name: str, value: object) -> None:
    results[name] = value


class SourceVisitor(cef.CefStringVisitor):
    def Visit(self, string: str) -> None:
        Record('page_source_has_marker', 'marker' in string)


class Client(cef.CefClient, cef.CefLoadHandler, cef.CefLifeSpanHandler, cef.CefDisplayHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefLoadHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefDisplayHandler.__init__(self)

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        Record('page_title', title)

    def OnLoadEnd(self, browser: cef.CefBrowser, frame: cef.CefFrame, httpStatusCode: int) -> None:
        if not frame.IsMain():
            return

        Record('page_status', httpStatusCode)
        frame.GetSource(SourceVisitor())
        cef.CefPostDelayedTask(cef.TID_UI, lambda: browser.GetHost().CloseBrowser(True), 500)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        cef.CefQuitMessageLoop()


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, view: cef.CefBrowserView) -> None:
        super().__init__()
        self.view = view

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.view)
        window.Show()


def CheckWithoutBrowser() -> None:
    Record('uri_encode', cef.CefURIEncode('a b/c', False))
    Record('mime_type', cef.CefGetMimeType('html'))
    Record('base64', cef.CefBase64Encode(b'ceffect', 7))

    dictionary = cef.CefDictionaryValue.Create()
    dictionary.SetInt('answer', 42)
    dictionary.SetString('name', 'cef')
    Record('dictionary', [dictionary.GetInt('answer'), dictionary.GetString('name'), dictionary.GetSize()])

    command_line = cef.CefCommandLine.CreateCommandLine()
    command_line.AppendSwitchWithValue('lang', 'en')
    Record('command_line', [command_line.HasSwitch('lang'), command_line.GetSwitchValue('lang')])

    order: list[int] = []
    cef.CefPostTask(cef.TID_UI, lambda: order.append(1))
    cef.CefPostTask(cef.TID_UI, lambda: order.append(2))
    cef.CefPostTask(cef.TID_UI, lambda: Record('task_order', order))


class App(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        CheckWithoutBrowser()

        view = cef.CefBrowserView.CreateBrowserView(Client(), PAGE(), cef.CefBrowserSettings(), None, None, None)
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(view))


def Run(main_args: cef.CefMainArgs, sandbox_info: object) -> int:
    app = App()
    exit_code = cef.CefExecuteProcess(main_args, app, sandbox_info)

    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()
    settings.root_cache_path = os.environ['CEFFECT_TEST_CACHE']

    if not cef.CefInitialize(main_args, settings, app, sandbox_info):
        return 1

    cef.CefRunMessageLoop()
    cef.CefShutdown()

    with open(os.environ['CEFFECT_TEST_RESULTS'], 'w') as results_file:
        json.dump(results, results_file)

    return 0


if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    def RunWinMain(hInstance: int, lpCmdLine: str, nCmdShow: int, sandbox_info: object, version_info: object) -> int:
        return Run(cef.CefMainArgs(hInstance), sandbox_info)

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    sys.exit(Run(cef.CefMainArgs(len(sys.argv), sys.argv), None))
