# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


# Gives the page widget.drag(), widget.pin(on) and widget.close(), in the renderer
# process. Each sends the browser process a message named after the function.
class WidgetHandler(cef.CefV8Handler):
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
        message = cef.CefProcessMessage.Create(name)
        if frame and message and (message_arguments := message.GetArgumentList()):
            if arguments:
                message_arguments.SetBool(0, arguments[0].GetBoolValue())
            frame.SendProcessMessage(cef.PID_BROWSER, message)
        return True


class RendererApp(cef.CefApp, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefRenderProcessHandler methods:
    def OnContextCreated(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        handler = WidgetHandler()
        widget = cef.CefV8Value.CreateObject(None, None)
        global_object = context.GetGlobal()
        if not widget or not global_object:
            return
        for name in ('drag', 'pin', 'close'):
            widget.SetValue(name, cef.CefV8Value.CreateFunction(name, handler), cef.V8_PROPERTY_ATTRIBUTE_READONLY)
        global_object.SetValue('widget', widget, cef.V8_PROPERTY_ATTRIBUTE_READONLY)


def CreateRendererProcessApp() -> cef.CefApp | None:
    return RendererApp()
