# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef


# Implementation of CefApp for the renderer process.
class RendererApp(cef.CefApp, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

        # Handles the renderer side of query routing.
        self.message_router: cef.CefMessageRouterRendererSide | None = None

    # CefApp methods:
    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefRenderProcessHandler methods:
    def OnWebKitInitialized(self) -> None:
        # Create the renderer-side router for query handling.
        self.message_router = cef.CefMessageRouterRendererSide.Create(cef.CefMessageRouterConfig())

    def OnContextCreated(
        self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context
    ) -> None:
        assert self.message_router

        self.message_router.OnContextCreated(browser, frame, context)

    def OnContextReleased(
        self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context
    ) -> None:
        assert self.message_router

        self.message_router.OnContextReleased(browser, frame, context)

    def OnProcessMessageReceived(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        source_process: cef.cef_process_id_t,
        message: cef.CefProcessMessage,
    ) -> bool:
        assert self.message_router

        return self.message_router.OnProcessMessageReceived(browser, frame, source_process, message)


def CreateRendererProcessApp() -> cef.CefApp | None:
    return RendererApp()
