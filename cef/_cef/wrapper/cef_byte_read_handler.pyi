# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing_extensions import Buffer

from ..cef_stream import CefReadHandler

class CefByteReadHandler(CefReadHandler):
    """
    Thread safe implementation of the CefReadHandler class for reading an
    in-memory array of bytes.
    """

    def __init__(self, bytes: Buffer, size: int, source: object, /) -> None:
        """
        Create a new object for reading an array of bytes. An optional |source|
        reference can be kept to keep the underlying data source from being
        released while the reader exists.
        """
