# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Gives pages a window.native object implemented in Python, right in the renderer
# process that runs their JavaScript. No messages to the browser process: calls
# are synchronous, exceptions are thrown into JavaScript, ArrayBuffers are shared
# with Python without a copy, and slow work runs on a Python thread behind a
# Promise while the page stays responsive.

import ctypes
import hashlib
import platform
import sys
import threading
import time

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p


def sha256(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1 or not arguments[0].IsString():
        raise TypeError('sha256() takes a string')

    return cef.CefV8Value.CreateString(hashlib.sha256(arguments[0].GetStringValue().encode()).hexdigest())


def grayscale(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1 or not arguments[0].IsArrayBuffer():
        raise TypeError('grayscale() takes the ArrayBuffer of an ImageData')

    # The page's own memory, RGBA pixels. Writing to it changes them in place.
    pixels = arguments[0].GetArrayBufferData()
    if pixels is None:
        raise ValueError('the ArrayBuffer was detached')

    start = time.perf_counter()
    gray = bytes((77 * r + 150 * g + 29 * b) >> 8 for r, g, b in zip(pixels[0::4], pixels[1::4], pixels[2::4]))
    pixels[0::4] = pixels[1::4] = pixels[2::4] = gray
    return cef.CefV8Value.CreateDouble((time.perf_counter() - start) * 1000)


def CountPrimes(limit: int) -> int:
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b'\0\0'
    for number in range(2, int(limit**0.5) + 1):
        if sieve[number]:
            sieve[number * number :: number] = bytes(len(range(number * number, limit + 1, number)))
    return sum(sieve)


def primes(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1 or not arguments[0].IsInt():
        raise TypeError('primes() takes an integer')

    limit = arguments[0].GetIntValue()
    promise = cef.CefV8Value.CreatePromise()
    context = cef.CefV8Context.GetCurrentContext()
    assert promise and context

    # V8 is only used on the renderer thread, the result goes back there.
    def Resolve(count: int) -> None:
        if context.IsValid():
            context.Enter()
            promise.ResolvePromise(cef.CefV8Value.CreateInt(count))
            context.Exit()

    def Work() -> None:
        count = CountPrimes(limit)
        cef.CefPostTask(cef.TID_RENDERER, lambda: Resolve(count))

    threading.Thread(target=Work, daemon=True).start()
    return promise


FUNCTIONS = {function.__name__: function for function in (sha256, grayscale, primes)}


class Handler(cef.CefV8Handler):
    def Execute(
        self,
        name: str,
        object: cef.CefV8Value,
        arguments: list[cef.CefV8Value],
        retval: cef.CefRefPtr[cef.CefV8Value],
        exception: cef.CefString,
    ) -> bool:
        try:
            retval.value = FUNCTIONS[name](arguments)
        except Exception as error:
            # Thrown as an Error in JavaScript.
            exception.value = f'{type(error).__name__}: {error}'
        return True


# Properties computed when read, window.native.version here.
class Accessor(cef.CefV8Accessor):
    def Get(
        self, name: str, object: cef.CefV8Value, retval: cef.CefRefPtr[cef.CefV8Value], exception: cef.CefString
    ) -> bool:
        if name == 'version':
            retval.value = cef.CefV8Value.CreateString(f'Python {platform.python_version()}')
            return True
        return False


class Client(cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        if browser_view := cef.CefBrowserView.GetForBrowser(browser):
            if window := browser_view.GetWindow():
                window.SetTitle(title)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        cef.CefQuitMessageLoop()


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)
        window.CenterWindow(cef.CefSize(760, 760))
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
        encoded = HTML.encode()
        url = 'data:text/html;base64,' + cef.CefURIEncode(cef.CefBase64Encode(encoded, len(encoded)), False)
        browser_view = cef.CefBrowserView.CreateBrowserView(Client(), url, cef.CefBrowserSettings(), None, None, None)
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))

    # CefRenderProcessHandler methods, in the renderer before any script of the page runs:
    def OnContextCreated(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        native = cef.CefV8Value.CreateObject(Accessor(), None)
        global_object = context.GetGlobal()
        assert native and global_object

        native.SetValue('version', cef.V8_PROPERTY_ATTRIBUTE_READONLY)
        handler = Handler()
        for name in FUNCTIONS:
            native.SetValue(name, cef.CefV8Value.CreateFunction(name, handler), cef.V8_PROPERTY_ATTRIBUTE_READONLY)

        global_object.SetValue('native', native, cef.V8_PROPERTY_ATTRIBUTE_READONLY)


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


