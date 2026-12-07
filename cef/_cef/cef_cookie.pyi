# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

from .cef_callback import CefCompletionCallback
from .internal.cef_types import CefCookie

class CefCookieManager:
    """
    Class used for managing cookies. The methods of this class may be called on
    any thread unless otherwise indicated.
    """

    @staticmethod
    def GetGlobalManager(callback: CefCompletionCallback | None, /) -> CefCookieManager:
        """
        Returns the global cookie manager. By default data will be stored at
        cef_settings_t.cache_path if specified or in memory otherwise. If
        |callback| is non-NULL it will be executed asnychronously on the UI thread
        after the manager's storage has been initialized. Using this method is
        equivalent to calling
        CefRequestContext::GetGlobalContext()->GetDefaultCookieManager().
        """

    def VisitAllCookies(self, visitor: CefCookieVisitor, /) -> bool:
        """
        Visit all cookies on the UI thread. The returned cookies are ordered by
        longest path, then by earliest creation date. Returns false if cookies
        cannot be accessed.
        """

    def VisitUrlCookies(
        self, url: str, includeHttpOnly: bool, visitor: CefCookieVisitor, /
    ) -> bool:
        """
        Visit a subset of cookies on the UI thread. The results are filtered by
        the given url scheme, host, domain and path. If |includeHttpOnly| is true
        HTTP-only cookies will also be included in the results. The returned
        cookies are ordered by longest path, then by earliest creation date.
        Returns false if cookies cannot be accessed.
        """

    def SetCookie(
        self, url: str, cookie: CefCookie, callback: CefSetCookieCallback | None, /
    ) -> bool:
        """
        Sets a cookie given a valid URL and explicit user-provided cookie
        attributes. This function expects each attribute to be well-formed. It
        will check for disallowed characters (e.g. the ';' character is disallowed
        within the cookie value attribute) and fail without setting the cookie if
        such characters are found. If |callback| is non-NULL it will be executed
        asnychronously on the UI thread after the cookie has been set. Returns
        false if an invalid URL is specified or if cookies cannot be accessed.
        """

    def DeleteCookies(
        self, url: str, cookie_name: str, callback: CefDeleteCookiesCallback | None, /
    ) -> bool:
        """
        Delete all cookies that match the specified parameters. If both |url| and
        |cookie_name| values are specified all host and domain cookies matching
        both will be deleted. If only |url| is specified all host cookies (but not
        domain cookies) irrespective of path will be deleted. If |url| is empty
        all cookies for all hosts and domains will be deleted. If |callback| is
        non-NULL it will be executed asnychronously on the UI thread after the
        cookies have been deleted. Returns false if a non-empty invalid URL is
        specified or if cookies cannot be accessed. Cookies can alternately be
        deleted using the Visit*Cookies() methods.
        """

    def FlushStore(self, callback: CefCompletionCallback | None, /) -> bool:
        """
        Flush the backing store (if any) to disk. If |callback| is non-NULL it
        will be executed asnychronously on the UI thread after the flush is
        complete. Returns false if cookies cannot be accessed.
        """

class CefCookieVisitor:
    """
    Interface to implement for visiting cookie values. The methods of this class
    will always be called on the UI thread.
    """

    def __init__(self, /) -> None: ...
    def Visit(
        self, cookie: CefCookie, count: int, total: int, deleteCookie: ctypes.c_bool, /
    ) -> bool:
        """
        Method that will be called once for each cookie. |count| is the 0-based
        index for the current cookie. |total| is the total number of cookies.
        Set |deleteCookie| to true to delete the cookie currently being visited.
        Return false to stop visiting cookies. This method may never be called if
        no cookies are found.
        """

class CefSetCookieCallback:
    """
    Interface to implement to be notified of asynchronous completion via
    CefCookieManager::SetCookie().
    """

    def __init__(self, /) -> None: ...
    def OnComplete(self, success: bool, /) -> None:
        """
        Method that will be called upon completion. |success| will be true if the
        cookie was set successfully.
        """

class CefDeleteCookiesCallback:
    """
    Interface to implement to be notified of asynchronous completion via
    CefCookieManager::DeleteCookies().
    """

    def __init__(self, /) -> None: ...
    def OnComplete(self, num_deleted: int, /) -> None:
        """
        Method that will be called upon completion. |num_deleted| will be the
        number of cookies that were deleted.
        """
