# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef
from examples.shared import client_util, resource_util

from .scheme_strings import kDomain, kFileName, kScheme


# Implementation of the scheme handler for client:// requests.
class ClientSchemeHandler(cef.CefResourceHandler):
    def __init__(self) -> None:
        super().__init__()

        self.data = b''
        self.mime_type = ''
        self.offset = 0

    def ProcessRequest(self, request: cef.CefRequest, callback: cef.CefCallback) -> bool:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        url = request.GetURL()

        if kFileName in url:
            # Load the response html.
            html_bytes = resource_util.GetResourceString(kFileName)

            if not html_bytes:
                return False

            # Insert the request contents.
            self.data = html_bytes.replace(
                b'$REQUEST$', client_util.DumpRequestContents(request).encode(), 1
            )
            self.mime_type = 'text/html'

            # Indicate that the headers are available.
            callback.Continue()
            return True

        if 'logo.png' not in url:
            return False

        # Load the response image.
        logo_bytes = resource_util.GetResourceString('logo.png')

        if not logo_bytes:
            return False

        self.data = logo_bytes
        self.mime_type = 'image/png'

        # Indicate that the headers are available.
        callback.Continue()
        return True

    def GetResponseHeaders(
        self, response: cef.CefResponse, response_length: ctypes.c_int64, redirectUrl: cef.CefString
    ) -> None:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        assert self.data

        response.SetMimeType(self.mime_type)
        response.SetStatus(200)

        # Set the resulting response length.
        response_length.value = len(self.data)

    def Cancel(self) -> None:
        assert cef.CefCurrentlyOn(cef.TID_IO)

    def ReadResponse(
        self,
        data_out: memoryview,
        bytes_to_read: int,
        bytes_read: ctypes.c_int,
        callback: cef.CefCallback,
    ) -> bool:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        bytes_read.value = 0

        if self.offset >= len(self.data):
            return False

        # Copy the next block of data into the buffer.
        transfer_size = min(bytes_to_read, len(self.data) - self.offset)

        data_out[:transfer_size] = self.data[self.offset : self.offset + transfer_size]
        self.offset += transfer_size

        bytes_read.value = transfer_size

        return True


# Implementation of the factory for creating scheme handlers.
class ClientSchemeHandlerFactory(cef.CefSchemeHandlerFactory):
    # Return a new scheme handler instance to handle the request.
    def Create(
        self,
        browser: cef.CefBrowser | None,
        frame: cef.CefFrame | None,
        scheme_name: str,
        request: cef.CefRequest,
    ) -> cef.CefResourceHandler:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        return ClientSchemeHandler()


# Create and register the custom scheme handler factory.
def RegisterSchemeHandlerFactory() -> None:
    cef.CefRegisterSchemeHandlerFactory(kScheme, kDomain, ClientSchemeHandlerFactory())
