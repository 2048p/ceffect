# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import functools
import queue
import sys
import threading
import tkinter
import tkinter.ttk
from collections.abc import Callable

import cef

if sys.platform == 'win32':
    from .browser_window_tkinter_browser_win import PlatformResize
else:
    from .browser_window_tkinter_browser_linux import PlatformResize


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

        self.back = tkinter.ttk.Button(
            toolbar, text='<', width=3, command=lambda: self.OnBrowser(cef.CefBrowser.GoBack)
        )
        self.forward = tkinter.ttk.Button(
            toolbar, text='>', width=3, command=lambda: self.OnBrowser(cef.CefBrowser.GoForward)
        )
        self.reload = tkinter.ttk.Button(toolbar, text='Reload', command=self.OnReload)
        self.address = tkinter.StringVar()
        address_entry = tkinter.ttk.Entry(toolbar, textvariable=self.address)

        address_entry.bind('<Return>', lambda key_event: self.OnGo())

        for button in (self.back, self.forward, self.reload):
            button.pack(side='left', padx=(0, 4))

        address_entry.pack(side='left', fill='x', expand=True, padx=4)
        tkinter.ttk.Button(toolbar, text='Go', command=self.OnGo).pack(side='left')

        statusbar = tkinter.ttk.Frame(self.root, padding=(6, 2))

        statusbar.pack(side='bottom', fill='x')

        self.status = tkinter.StringVar()
        self.progress = tkinter.DoubleVar()

        tkinter.ttk.Label(statusbar, textvariable=self.status).pack(
            side='left', fill='x', expand=True
        )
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

        if is_loading:
            return

        self.progress.set(0)

    # Runs |method| of the browser on CEF's UI thread.
    def OnBrowser(self, method: Callable[[cef.CefBrowser], object]) -> None:
        browser = self.browser

        if not browser:
            return

        cef.CefPostTask(cef.TID_UI, lambda: method(browser))

    def OnReload(self) -> None:
        self.OnBrowser(
            cef.CefBrowser.StopLoad if self.reload.cget('text') == 'Stop' else cef.CefBrowser.Reload
        )

    def OnGo(self) -> None:
        url = self.address.get().strip()

        if not url:
            return

        if '://' not in url:
            url = 'https://' + url

        def Load(browser: cef.CefBrowser) -> None:
            frame = browser.GetMainFrame()

            if not frame:
                return

            frame.LoadURL(url)

        self.OnBrowser(Load)

    def OnResize(self, event: object = None) -> None:
        if not self.browser:
            return

        PlatformResize(self.browser, self.view.winfo_width(), self.view.winfo_height())

    def OnMove(self, event: tkinter.Event) -> None:
        # Lets the page place its popups (a <select> list...) where they belong.
        if event.widget is not self.root:
            return

        self.OnBrowser(lambda browser: browser.GetHost().NotifyMoveOrResizeStarted())

    def OnClose(self) -> None:
        # Tearing tkinter's window down destroys the browser's with it.
        if self.closing:
            self.root.destroy()
            return

        if not self.browser:
            self.root.destroy()
            return

        # Unload handlers run first, then DoClose() asks to close again.
        self.OnBrowser(lambda browser: browser.GetHost().CloseBrowser(False))
