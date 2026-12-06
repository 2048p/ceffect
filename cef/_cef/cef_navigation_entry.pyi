# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_ssl_status import CefSSLStatus
from .internal.cef_time_wrappers import CefBaseTime
from .internal.cef_types import cef_transition_type_t

class CefNavigationEntry:
    """
    Class used to represent an entry in navigation history.
    """

    TransitionType: TypeAlias = cef_transition_type_t

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. Do not call any other methods if
        this function returns false.
        """

    def GetURL(self, /) -> str:
        """
        Returns the actual URL of the page. For some pages this may be data: URL
        or similar. Use GetDisplayURL() to return a display-friendly version.
        """

    def GetDisplayURL(self, /) -> str:
        """
        Returns a display-friendly version of the URL.
        """

    def GetOriginalURL(self, /) -> str:
        """
        Returns the original URL that was entered by the user before any
        redirects.
        """

    def GetTitle(self, /) -> str:
        """
        Returns the title set by the page. This value may be empty.
        """

    def GetTransitionType(self, /) -> cef_transition_type_t:
        """
        Returns the transition type which indicates what the user did to move to
        this page from the previous page.
        """

    def HasPostData(self, /) -> bool:
        """
        Returns true if this navigation includes post data.
        """

    def GetCompletionTime(self, /) -> CefBaseTime:
        """
        Returns the time for the last known successful navigation completion. A
        navigation may be completed more than once if the page is reloaded. May be
        0 if the navigation has not yet completed.
        """

    def GetHttpStatusCode(self, /) -> int:
        """
        Returns the HTTP status code for the last known successful navigation
        response. May be 0 if the response has not yet been received or if the
        navigation has not yet completed.
        """

    def GetSSLStatus(self, /) -> CefSSLStatus | None:
        """
        Returns the SSL information for this navigation entry.
        """
