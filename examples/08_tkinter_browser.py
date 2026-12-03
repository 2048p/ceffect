# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A browser inside a tkinter app: tkinter draws the toolbar and status bar, CEF
# draws the page into a tkinter frame as a child window.
#
# Each runs its own message loop on its own thread. tkinter keeps the main
# thread, CEF gets a UI thread of its own (multi_threaded_message_loop). CEF's
# callbacks queue what tkinter has to show and tkinter runs it, browser calls
# from tkinter are posted to CEF's UI thread. Neither thread ever waits on the
# other.

import ctypes
import functools
import queue
import sys
import threading
import tkinter
import tkinter.ttk
from collections.abc import Callable

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

user32 = ctypes.WinDLL('user32')
user32.SetWindowPos.argtypes = [ctypes.c_void_p, ctypes.c_void_p, *[ctypes.c_int] * 4, ctypes.c_uint]

SWP_NOZORDER = 0x4
SWP_NOACTIVATE = 0x10
SWP_ASYNCWINDOWPOS = 0x4000

HOME = 'https://www.python.org'


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefLoadHandler):
    def __init__(self, ui: 'BrowserWindow') -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefLoadHandler.__init__(self)

        self.ui = ui

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    # On CEF's UI thread, everything for tkinter goes through ui.Queue.
    def OnAddressChange(self, browser: cef.CefBrowser, frame: cef.CefFrame, url: str) -> None:
        if frame.IsMain():
            self.ui.Queue(self.ui.SetAddress, url)

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        self.ui.Queue(self.ui.root.title, title)

    def OnStatusMessage(self, browser: cef.CefBrowser, value: str) -> None:
        self.ui.Queue(self.ui.status.set, value)

    def OnLoadingProgressChange(self, browser: cef.CefBrowser, progress: float) -> None:
        self.ui.Queue(self.ui.progress.set, progress * 100)

    def OnLoadingStateChange(self, browser: cef.CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool) -> None:
        self.ui.Queue(self.ui.SetNavigation, isLoading, canGoBack, canGoForward)

    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.ui.Queue(self.ui.SetBrowser, browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # The browser is ready to go, CEF now sends the tkinter window a close
        # notification (WM_CLOSE) and that one is let through.
        self.ui.closing = True
        return False

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # tkinter is gone by now, nothing else touches the browser.
        self.ui.browser = None
        self.ui.closed.set()


class App(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self, ui: 'BrowserWindow') -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

        self.ui = ui

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    # On CEF's UI thread, where tkinter can't be used, once it's running.
    def OnContextInitialized(self) -> None:
        window_info = cef.CefWindowInfo()
        window_info.SetAsChild(self.ui.view_handle, cef.CefRect(0, 0, *self.ui.view_size))

        # Alloy style is the one meant for embedding, no Chrome UI of its own.
        window_info.runtime_style = cef.CEF_RUNTIME_STYLE_ALLOY

        cef.CefBrowserHost.CreateBrowser(window_info, Client(self.ui), HOME, cef.CefBrowserSettings(), None, None)


class BrowserWindow:
    def __init__(self) -> None:
        self.browser: cef.CefBrowser | None = None
        self.closing = False
        self.closed = threading.Event()
        self.queue: queue.SimpleQueue[Callable[[], object]] = queue.SimpleQueue()

        self.root = tkinter.Tk()
        self.root.title('tkinter browser')
        self.root.geometry('1100x760')
        self.root.protocol('WM_DELETE_WINDOW', self.OnClose)

        toolbar = tkinter.ttk.Frame(self.root, padding=4)
        toolbar.pack(fill='x')
        self.back = tkinter.ttk.Button(toolbar, text='<', width=3, command=lambda: self.OnBrowser(cef.CefBrowser.GoBack))
        self.forward = tkinter.ttk.Button(
            toolbar, text='>', width=3, command=lambda: self.OnBrowser(cef.CefBrowser.GoForward)
        )
        self.reload = tkinter.ttk.Button(toolbar, text='Reload', command=self.OnReload)
        self.address = tkinter.StringVar()
        entry = tkinter.ttk.Entry(toolbar, textvariable=self.address)
        entry.bind('<Return>', lambda event: self.OnGo())
        go = tkinter.ttk.Button(toolbar, text='Go', command=self.OnGo)
        for widget in (self.back, self.forward, self.reload):
            widget.pack(side='left', padx=(0, 4))
        entry.pack(side='left', fill='x', expand=True, padx=4)
        go.pack(side='left')

        statusbar = tkinter.ttk.Frame(self.root, padding=(6, 2))
        statusbar.pack(side='bottom', fill='x')
        self.status = tkinter.StringVar()
        self.progress = tkinter.DoubleVar()
        tkinter.ttk.Label(statusbar, textvariable=self.status).pack(side='left', fill='x', expand=True)
        tkinter.ttk.Progressbar(statusbar, variable=self.progress, length=120).pack(side='right')

        # CEF's child window goes in here, the frame only gives it a window handle.
        self.view = tkinter.Frame(self.root, background='white')
        self.view.pack(fill='both', expand=True)
        self.view.bind('<Configure>', self.OnResize)
        self.root.bind('<Configure>', self.OnMove)

        # The frame needs its window handle before CEF can put a browser in it.
        self.root.update()
        self.view_handle = self.view.winfo_id()
        self.view_size = (self.view.winfo_width(), self.view.winfo_height())

        self.SetNavigation(True, False, False)
        self.Poll()

    # From CEF's UI thread, runs |function| on tkinter's.
    def Queue(self, function: Callable[..., object], *args: object) -> None:
        self.queue.put(functools.partial(function, *args))

    def Poll(self) -> None:
        while not self.queue.empty():
            self.queue.get()()
        self.root.after(15, self.Poll)

    def SetBrowser(self, browser: cef.CefBrowser) -> None:
        self.browser = browser
        self.OnResize()

    def SetAddress(self, url: str) -> None:
        self.address.set(url)

    def SetNavigation(self, is_loading: bool, can_go_back: bool, can_go_forward: bool) -> None:
        self.back.state(['!disabled' if can_go_back else 'disabled'])
        self.forward.state(['!disabled' if can_go_forward else 'disabled'])
        self.reload.configure(text='Stop' if is_loading else 'Reload')
        if not is_loading:
            self.progress.set(0)

    # Runs |method| of the browser on CEF's UI thread.
    def OnBrowser(self, method: Callable[[cef.CefBrowser], object]) -> None:
        if browser := self.browser:
            cef.CefPostTask(cef.TID_UI, lambda: method(browser))

    def OnReload(self) -> None:
        self.OnBrowser(cef.CefBrowser.StopLoad if self.reload.cget('text') == 'Stop' else cef.CefBrowser.Reload)

    def OnGo(self) -> None:
        url = self.address.get().strip()
        if url and '://' not in url:
            url = 'https://' + url
        if url:
            self.OnBrowser(lambda browser: (frame := browser.GetMainFrame()) and frame.LoadURL(url))

    def OnResize(self, event: object = None) -> None:
        # The browser's window belongs to CEF's UI thread, it gets the move as a
        # message instead of this thread waiting for it.
        if self.browser and (hwnd := self.browser.GetHost().GetWindowHandle()):
            flags = SWP_NOZORDER | SWP_NOACTIVATE | SWP_ASYNCWINDOWPOS
            user32.SetWindowPos(hwnd, None, 0, 0, self.view.winfo_width(), self.view.winfo_height(), flags)

    def OnMove(self, event: tkinter.Event) -> None:
        # Lets the page place its popups (a <select> list...) where they belong.
        if event.widget is self.root:
            self.OnBrowser(lambda browser: browser.GetHost().NotifyMoveOrResizeStarted())

    def OnClose(self) -> None:
        if self.closing or not self.browser:
            # Tearing tkinter's window down destroys the browser's with it.
            self.root.destroy()
        else:
            # Unload handlers run first, then DoClose() asks to close again.
            self.OnBrowser(lambda browser: browser.GetHost().CloseBrowser(False))


def main() -> int:
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))

    exit_code = cef.CefExecuteProcess(main_args, None, None)
    if exit_code >= 0:
        return exit_code

    ui = BrowserWindow()

    settings = cef.CefSettings()
    settings.no_sandbox = True
    settings.multi_threaded_message_loop = True

    if not cef.CefInitialize(main_args, settings, App(ui), None):
        return cef.CefGetExitCode()

    ui.root.mainloop()

    # CEF can only shut down once its last browser is gone.
    ui.closed.wait()
    cef.CefShutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
