# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef

from .message_strings import kCommandMessage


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


class RendererApp(cef.CefApp, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefRenderProcessHandler methods:
    def OnContextCreated(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        function = cef.CefV8Value.CreateFunction('sendToPython', SendHandler())
        if global_object := context.GetGlobal():
            global_object.SetValue('sendToPython', function, cef.V8_PROPERTY_ATTRIBUTE_READONLY)


def CreateRendererProcessApp() -> cef.CefApp | None:
    return RendererApp()
