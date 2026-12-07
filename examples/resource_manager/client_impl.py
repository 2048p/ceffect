# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import functools

import cef
from examples.shared import client_util, resource_util


# Demonstrate a custom Provider implementation by dumping the request contents.
class RequestDumpResourceProvider(cef.CefResourceManager.Provider):
    def __init__(self, url: str) -> None:
        super().__init__()

        assert url

        self.url = url

    def OnRequest(self, request: cef.CefResourceManager.Request) -> bool:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        if request.url() != self.url:
            # Not handled by this provider.
            return False

        dump_html = (
            '<html><body bgcolor="white"><pre>'
            + client_util.DumpRequestContents(request.request())
            + '</pre></body></html>'
        ).encode()
        stream = cef.CefStreamReader.CreateForData(dump_html, len(dump_html))

        assert stream

        request.Continue(cef.CefStreamResourceHandler('text/html', stream))
        return True


# Add example Providers to the CefResourceManager.
def SetupResourceManager(resource_manager: cef.CefResourceManager) -> None:
    if not cef.CefCurrentlyOn(cef.TID_IO):
        # Execute on the browser IO thread.
        cef.CefPostTask(cef.TID_IO, functools.partial(SetupResourceManager, resource_manager))
        return

    test_origin = resource_util.kTestOrigin

    # Add the Provider for dumping request contents.
    resource_manager.AddProvider(RequestDumpResourceProvider(test_origin + 'request.html'), 0, '')

    # Add the Provider for bundled resource files.
    # Read individual resource files from a directory on disk.
    resource_dir = resource_util.GetResourceDir()

    if not resource_dir:
        return

    resource_manager.AddDirectoryProvider(test_origin, resource_dir, 100, '')


# Implementation of client handlers.
class Client(
    cef.CefClient,
    cef.CefDisplayHandler,
    cef.CefLifeSpanHandler,
    cef.CefRequestHandler,
    cef.CefResourceRequestHandler,
):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefRequestHandler.__init__(self)
        cef.CefResourceRequestHandler.__init__(self)

        # Manages the registration and delivery of resources.
        self.resource_manager = cef.CefResourceManager()

        SetupResourceManager(self.resource_manager)

    # CefClient methods:
    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetRequestHandler(self) -> cef.CefRequestHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        # Call the default shared implementation.
        client_util.OnTitleChange(browser, title)

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        client_util.OnAfterCreated(browser)

    def DoClose(self, browser: cef.CefBrowser) -> bool:
        # Call the default shared implementation.
        return client_util.DoClose(browser)

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        # Call the default shared implementation.
        client_util.OnBeforeClose(browser)

    # CefRequestHandler methods:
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

    # CefResourceRequestHandler methods:
    def OnBeforeResourceLoad(
        self,
        browser: cef.CefBrowser | None,
        frame: cef.CefFrame | None,
        request: cef.CefRequest,
        callback: cef.CefCallback,
    ) -> cef.cef_return_value_t:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        return self.resource_manager.OnBeforeResourceLoad(browser, frame, request, callback)

    def GetResourceHandler(
        self, browser: cef.CefBrowser | None, frame: cef.CefFrame | None, request: cef.CefRequest
    ) -> cef.CefResourceHandler | None:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        return self.resource_manager.GetResourceHandler(browser, frame, request)
