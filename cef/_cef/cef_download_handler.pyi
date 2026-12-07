# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .cef_download_item import CefDownloadItem

class CefBeforeDownloadCallback:
    """
    Callback interface used to asynchronously continue a download.
    """

    def Continue(self, download_path: str, show_dialog: bool, /) -> None:
        """
        Call to continue the download. Set |download_path| to the full file path
        for the download including the file name or leave blank to use the
        suggested name and the default temp directory. Set |show_dialog| to true
        if you do wish to show the default "Save As" dialog.
        """

class CefDownloadItemCallback:
    """
    Callback interface used to asynchronously cancel a download.
    """

    def Cancel(self, /) -> None:
        """
        Call to cancel the download.
        """

    def Pause(self, /) -> None:
        """
        Call to pause the download.
        """

    def Resume(self, /) -> None:
        """
        Call to resume the download.
        """

class CefDownloadHandler:
    """
    Class used to handle file downloads. The methods of this class will called
    on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def CanDownload(self, browser: CefBrowser, url: str, request_method: str, /) -> bool:
        """
        Called before a download begins in response to a user-initiated action
        (e.g. alt + link click or link click that returns a `Content-Disposition:
        attachment` response from the server). |url| is the target download URL
        and |request_method| is the target method (GET, POST, etc). Return true to
        proceed with the download or false to cancel the download.
        """

    def OnBeforeDownload(
        self,
        browser: CefBrowser,
        download_item: CefDownloadItem,
        suggested_name: str,
        callback: CefBeforeDownloadCallback,
        /,
    ) -> bool:
        """
        Called before a download begins. |suggested_name| is the suggested name
        for the download file. Return true and execute |callback| either
        asynchronously or in this method to continue or cancel the download.
        Return false to proceed with default handling (cancel with Alloy style,
        download shelf with Chrome style). Do not keep a reference to
        |download_item| outside of this method.
        """

    def OnDownloadUpdated(
        self,
        browser: CefBrowser,
        download_item: CefDownloadItem,
        callback: CefDownloadItemCallback,
        /,
    ) -> None:
        """
        Called when a download's status or progress information has been updated.
        This may be called multiple times before and after OnBeforeDownload().
        Execute |callback| either asynchronously or in this method to cancel the
        download if desired. Do not keep a reference to |download_item| outside of
        this method.
        """
