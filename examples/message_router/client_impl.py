# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef
from examples.shared import client_util, resource_util

kTestMessageName = 'MessageRouterTest'


# Handle messages in the browser process.
class MessageHandler(cef.CefMessageRouterBrowserSide.Handler):
    def __init__(self, startup_url: str) -> None:
        super().__init__()

        self.startup_url = startup_url

    # Called due to cefQuery execution in message_router.html.
    def OnQuery(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        query_id: int,
        request: str | cef.CefBinaryBuffer,
        persistent: bool,
        callback: cef.CefMessageRouterBrowserSide.Callback,
    ) -> bool:
        # Only handle messages from the startup URL.
        url = frame.GetURL()
        if not url.startswith(self.startup_url):
            return False

        # Binary requests go to the other OnQuery() overload, which C++ leaves as is.
        if not isinstance(request, str):
            return False

        message_name = request
        if message_name.startswith(kTestMessageName):
            # Reverse the string and return.
            result = message_name[len(kTestMessageName) + 1 :]
            callback.Success(result[::-1])
            return True

        return False


# Implementation of client handlers.
class Client(
    cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefRequestHandler, cef.CefResourceRequestHandler
):
    def __init__(self, startup_url: str) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefRequestHandler.__init__(self)
        cef.CefResourceRequestHandler.__init__(self)

        # Handles the browser side of query routing.
        self.message_router: cef.CefMessageRouterBrowserSide | None = None
        self.message_handler: MessageHandler | None = None

        self.startup_url = startup_url

        # Track the number of browsers using this Client.
        self.browser_ct = 0

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetRequestHandler(self) -> cef.CefRequestHandler:
        return self

    def OnProcessMessageReceived(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        source_process: cef.cef_process_id_t,
        message: cef.CefProcessMessage,
    ) -> bool:
        assert cef.CefCurrentlyOn(cef.TID_UI)
        assert self.message_router

        return self.message_router.OnProcessMessageReceived(browser, frame, source_process, message)

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        # Call the default shared implementation.
        client_util.OnTitleChange(browser, title)

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        assert cef.CefCurrentlyOn(cef.TID_UI)

        if not self.message_router:
            # Create the browser-side router for query handling.
            config = cef.CefMessageRouterConfig()
            self.message_router = cef.CefMessageRouterBrowserSide.Create(config)

            # Register handlers with the router.
            self.message_handler = MessageHandler(self.startup_url)
            self.message_router.AddHandler(self.message_handler, False)

        self.browser_ct += 1

        # Call the default shared implementation.
        client_util.OnAfterCreated(browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # Call the default shared implementation.
        return client_util.DoClose(browser)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        assert cef.CefCurrentlyOn(cef.TID_UI)
        assert self.message_router and self.message_handler

        self.browser_ct -= 1
        if self.browser_ct == 0:
            # Free the router when the last browser is closed.
            self.message_router.RemoveHandler(self.message_handler)
            self.message_handler = None
            self.message_router = None

        # Call the default shared implementation.
        client_util.OnBeforeClose(browser)

    # CefRequestHandler methods:
    def OnBeforeBrowse(
        self, browser: cef.CefBrowser, frame: cef.CefFrame, request: cef.CefRequest, user_gesture: bool, is_redirect: bool
    ) -> bool:
        assert cef.CefCurrentlyOn(cef.TID_UI)
        assert self.message_router

        self.message_router.OnBeforeBrowse(browser, frame)
        return False

    def GetResourceRequestHandler(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        request: cef.CefRequest,
        is_navigation: bool,
        is_download: bool,
        request_initiator: str,
        disable_default_handling: ctypes.c_bool,
    ) -> cef.CefResourceRequestHandler:
        assert cef.CefCurrentlyOn(cef.TID_IO)
        return self

    def OnRenderProcessTerminated(
        self, browser: cef.CefBrowser, status: cef.cef_termination_status_t, error_code: int, error_string: str
    ) -> None:
        assert cef.CefCurrentlyOn(cef.TID_UI)
        assert self.message_router

        self.message_router.OnRenderProcessTerminated(browser)

    # CefResourceRequestHandler methods:
    def GetResourceHandler(
        self, browser: cef.CefBrowser | None, frame: cef.CefFrame | None, request: cef.CefRequest
    ) -> cef.CefResourceHandler | None:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        url = request.GetURL()

        # This is a minimal implementation of resource loading. For more complex
        # usage (multiple files, zip archives, custom handlers, etc.) you might want
        # to use CefResourceManager. See the "resource_manager" target for an
        # example implementation.
        resource_path = resource_util.GetResourcePath(url)
        if resource_path is not None:
            return resource_util.GetResourceHandler(resource_path)

        return None
