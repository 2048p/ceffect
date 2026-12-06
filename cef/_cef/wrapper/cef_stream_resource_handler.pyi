# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import overload

from ..cef_resource_handler import CefResourceHandler
from ..cef_stream import CefStreamReader

class CefStreamResourceHandler(CefResourceHandler):
    """
    Implementation of the CefResourceHandler class for reading from a CefStream.
    """

    @overload
    def __init__(self, mime_type: str, stream: CefStreamReader | None, /) -> None:
        """
        Create a new object with default response values.
        """
    @overload
    def __init__(
        self,
        status_code: int,
        status_text: str,
        mime_type: str,
        header_map: list[tuple[str, str]],
        stream: CefStreamReader | None,
        /,
    ) -> None:
        """
        Create a new object with explicit response values.
        """
