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


# Promises waiting for a thread, with the context they belong to. V8 objects are
# only touched on the renderer thread, the threads get a number.
pending: dict[int, tuple[cef.CefV8Context, cef.CefV8Value]] = {}
numbers = itertools.count()


def Resolve(number: int, count: int) -> None:
    context, promise = pending.pop(number)
    if context.IsValid():
        context.Enter()
        promise.ResolvePromise(cef.CefV8Value.CreateInt(count))
        context.Exit()


def Work(number: int, limit: int) -> None:
    count = CountPrimes(limit)
    cef.CefPostTask(cef.TID_RENDERER, lambda: Resolve(number, count))


def primes(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1 or not arguments[0].IsInt():
        raise TypeError('primes() takes an integer')

    promise = cef.CefV8Value.CreatePromise()
    context = cef.CefV8Context.GetCurrentContext()
    assert promise and context

    number = next(numbers)
    pending[number] = (context, promise)
    threading.Thread(target=Work, args=(number, arguments[0].GetIntValue()), daemon=True).start()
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


HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>window.native</title>
<style>
  body { font: 14px system-ui; margin: 24px; max-width: 680px; }
  section { margin-bottom: 24px; }
  h2 { font-size: 16px; margin: 0 0 8px; }
  input { font: inherit; width: 100%; padding: 4px; box-sizing: border-box; }
  code, output { font-family: Consolas, monospace; }
  canvas { display: block; margin: 8px 0; border-radius: 6px; }
  #ticker { display: inline-block; width: 60px; text-align: right; }
</style>
</head>
<body>
<p>Implemented by <code id="version"></code> inside this page's renderer process.</p>

<section>
  <h2>native.sha256(text)</h2>
  <input id="text" value="Hello from JavaScript">
  <p><output id="hash"></output></p>
  <button id="bad">native.sha256(42)</button> <output id="error"></output>
</section>

<section>
  <h2>native.grayscale(imageData.data.buffer)</h2>
  <canvas id="canvas" width="640" height="240"></canvas>
  <button id="gray">Grayscale in Python</button> <output id="took"></output>
</section>

<section>
  <h2>await native.primes(limit)</h2>
  <button id="primes">Count primes below 20,000,000 on a Python thread</button>
  <output id="count"></output>
  <p>The page keeps running meanwhile: <output id="ticker">0</output></p>
</section>

<script>
const $ = id => document.getElementById(id);
$('version').textContent = native.version;

const hash = () => $('hash').textContent = native.sha256($('text').value);
$('text').oninput = hash;
hash();

$('bad').onclick = () => {
  try { native.sha256(42); } catch (error) { $('error').textContent = error.message; }
};

const canvas = $('canvas').getContext('2d');
const gradient = canvas.createLinearGradient(0, 0, 640, 240);
['#ff595e', '#ffca3a', '#8ac926', '#1982c4', '#6a4c93'].forEach((color, i) => gradient.addColorStop(i / 4, color));
canvas.fillStyle = gradient;
canvas.fillRect(0, 0, 640, 240);
canvas.fillStyle = 'white';
canvas.font = 'bold 64px system-ui';
canvas.fillText('Hello, pixels', 110, 140);

$('gray').onclick = () => {
  const image = canvas.getImageData(0, 0, 640, 240);
  const took = native.grayscale(image.data.buffer);
  canvas.putImageData(image, 0, 0);
  $('took').textContent = took.toFixed(1) + ' ms in Python, no copies';
};

$('primes').onclick = async () => {
  $('count').textContent = 'counting...';
  const start = performance.now();
  const count = await native.primes(20000000);
  $('count').textContent = count.toLocaleString() + ' primes in ' + ((performance.now() - start) / 1000).toFixed(2) + ' s';
};

let frames = 0;
(function tick() { $('ticker').textContent = ++frames; requestAnimationFrame(tick); })();
</script>
</body>
</html>
"""


if __name__ == '__main__':
    sys.exit(main())
