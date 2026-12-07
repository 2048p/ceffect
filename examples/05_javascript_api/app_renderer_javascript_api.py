# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import hashlib
import itertools
import platform
import threading
import time

import cef


def sha256(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1:
        raise TypeError('sha256() takes a string')

    if not arguments[0].IsString():
        raise TypeError('sha256() takes a string')

    return cef.CefV8Value.CreateString(
        hashlib.sha256(arguments[0].GetStringValue().encode()).hexdigest()
    )


def grayscale(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1:
        raise TypeError('grayscale() takes the ArrayBuffer of an ImageData')

    if not arguments[0].IsArrayBuffer():
        raise TypeError('grayscale() takes the ArrayBuffer of an ImageData')

    # The page's own memory, RGBA pixels. Writing to it changes them in place.
    pixels = arguments[0].GetArrayBufferData()

    if not pixels:
        raise ValueError('the ArrayBuffer was detached')

    start_time = time.perf_counter()

    pixels[0::4] = pixels[1::4] = pixels[2::4] = bytes(
        (77 * red + 150 * green + 29 * blue) >> 8
        for red, green, blue in zip(pixels[0::4], pixels[1::4], pixels[2::4])
    )

    return cef.CefV8Value.CreateDouble((time.perf_counter() - start_time) * 1000)


def CountPrimes(limit: int) -> int:
    sieve = bytearray([1]) * (limit + 1)

    sieve[0:2] = b'\0\0'

    for number in range(2, int(limit**0.5) + 1):
        if not sieve[number]:
            continue

        sieve[number * number :: number] = bytes(len(range(number * number, limit + 1, number)))

    return sum(sieve)


# Promises waiting for a thread, with the context they belong to. V8 objects are
# only touched on the renderer thread, the threads get a number.
pending: dict[int, tuple[cef.CefV8Context, cef.CefV8Value]] = {}
numbers = itertools.count()


def Resolve(number: int, count: int) -> None:
    context, promise = pending.pop(number)

    if not context.IsValid():
        return

    context.Enter()
    promise.ResolvePromise(cef.CefV8Value.CreateInt(count))
    context.Exit()


def Work(number: int, limit: int) -> None:
    prime_count = CountPrimes(limit)

    cef.CefPostTask(cef.TID_RENDERER, lambda: Resolve(number, prime_count))


def primes(arguments: list[cef.CefV8Value]) -> cef.CefV8Value | None:
    if len(arguments) != 1:
        raise TypeError('primes() takes an integer')

    if not arguments[0].IsInt():
        raise TypeError('primes() takes an integer')

    promise = cef.CefV8Value.CreatePromise()
    context = cef.CefV8Context.GetCurrentContext()

    assert promise
    assert context

    thread_number = next(numbers)

    pending[thread_number] = (context, promise)

    threading.Thread(
        target=Work, args=(thread_number, arguments[0].GetIntValue()), daemon=True
    ).start()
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
        self,
        name: str,
        object: cef.CefV8Value,
        retval: cef.CefRefPtr[cef.CefV8Value],
        exception: cef.CefString,
    ) -> bool:
        if name != 'version':
            return False

        retval.value = cef.CefV8Value.CreateString(f'Python {platform.python_version()}')

        return True


class RendererApp(cef.CefApp, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefRenderProcessHandler methods, in the renderer before any script of the page runs:
    def OnContextCreated(
        self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context
    ) -> None:
        native = cef.CefV8Value.CreateObject(Accessor(), None)
        global_object = context.GetGlobal()

        assert native
        assert global_object

        native.SetValue('version', cef.V8_PROPERTY_ATTRIBUTE_READONLY)

        handler = Handler()

        for function_name in FUNCTIONS:
            native.SetValue(
                function_name,
                cef.CefV8Value.CreateFunction(function_name, handler),
                cef.V8_PROPERTY_ATTRIBUTE_READONLY,
            )

        global_object.SetValue('native', native, cef.V8_PROPERTY_ATTRIBUTE_READONLY)


def CreateRendererProcessApp() -> cef.CefApp | None:
    return RendererApp()
