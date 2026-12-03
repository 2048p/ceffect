# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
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

        handled = False

        url = request.GetURL()
        if kFileName in url:
            # Load the response html.
            if data := resource_util.GetResourceString(kFileName):
                # Insert the request contents.
                self.data = data.replace(b'$REQUEST$', client_util.DumpRequestContents(request).encode(), 1)

                handled = True
                self.mime_type = 'text/html'
        elif 'logo.png' in url:
            # Load the response image.
            if data := resource_util.GetResourceString('logo.png'):
                self.data = data
                handled = True
                self.mime_type = 'image/png'

        if handled:
            # Indicate that the headers are available.
            callback.Continue()
            return True

        return False

    def GetResponseHeaders(
        self, response: cef.CefResponse, response_length: ctypes.c_int64, redirectUrl: cef.CefString
    ) -> None:
        assert cef.CefCurrentlyOn(cef.TID_IO)

        assert self.data

        response.SetMimeType(self.mime_type)
        response.SetStatus(200)

        # Set the resulting response length.
        response_length.value = len(self.data)

