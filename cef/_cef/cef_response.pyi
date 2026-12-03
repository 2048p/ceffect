# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias
from .internal.cef_types import cef_errorcode_t

class CefResponse:
    """
    Class used to represent a web response. The methods of this class may be
    called on any thread.
    """

    HeaderMap: TypeAlias = list[tuple[str, str]]

    @staticmethod
    def Create() -> CefResponse:
        """
        Create a new CefResponse object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if this object is read-only.
        """

    def GetError(self, /) -> cef_errorcode_t:
        """
        Get the response error code. Returns ERR_NONE if there was no error.
        """

    def SetError(self, error: cef_errorcode_t, /) -> None:
        """
        Set the response error code. This can be used by custom scheme handlers
        to return errors during initial request processing.
        """

    def GetStatus(self, /) -> int:
        """
        Get the response status code.
        """

    def SetStatus(self, status: int, /) -> None:
        """
        Set the response status code.
        """

    def GetStatusText(self, /) -> str:
        """
        Get the response status text.
        """

    def SetStatusText(self, statusText: str, /) -> None:
        """
        Set the response status text.
        """

    def GetMimeType(self, /) -> str:
        """
        Get the response mime type.
        """

    def SetMimeType(self, mimeType: str, /) -> None:
        """
        Set the response mime type.
        """

    def GetCharset(self, /) -> str:
        """
        Get the response charset.
        """

