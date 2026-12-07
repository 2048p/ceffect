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
        if len(arguments) != 1:
            exception.value = 'sendToPython() takes a JSON string'

            return True

        if not arguments[0].IsString():
            exception.value = 'sendToPython() takes a JSON string'

            return True

        context = cef.CefV8Context.GetCurrentContext()

        if not context:
            return True

        frame = context.GetFrame()

        if not frame:
            return True

        message = cef.CefProcessMessage.Create(kCommandMessage)

        if not message:
            return True

        message_arguments = message.GetArgumentList()

        if not message_arguments:
            return True

        message_arguments.SetString(0, arguments[0].GetStringValue())
        frame.SendProcessMessage(cef.PID_BROWSER, message)
        return True


class RendererApp(cef.CefApp, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefRenderProcessHandler methods:
    def OnContextCreated(
        self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context
    ) -> None:
        global_object = context.GetGlobal()

        if not global_object:
            return

        global_object.SetValue(
            'sendToPython',
            cef.CefV8Value.CreateFunction('sendToPython', SendHandler()),
            cef.V8_PROPERTY_ATTRIBUTE_READONLY,
        )


def CreateRendererProcessApp() -> cef.CefApp | None:
    return RendererApp()
