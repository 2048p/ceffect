# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .internal.cef_time_wrappers import CefBaseTime
from .internal.cef_types import cef_download_interrupt_reason_t

class CefDownloadItem:
    """
    Class used to represent a download item.
    """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. Do not call any other methods if
        this function returns false.
        """

    def IsInProgress(self, /) -> bool:
        """
        Returns true if the download is in progress.
        """

    def IsComplete(self, /) -> bool:
        """
        Returns true if the download is complete.
        """

    def IsCanceled(self, /) -> bool:
        """
        Returns true if the download has been canceled.
        """

    def IsInterrupted(self, /) -> bool:
        """
        Returns true if the download has been interrupted.
        """

    def IsPaused(self, /) -> bool:
        """
        Returns true if the download has been paused.
        """

    def GetInterruptReason(self, /) -> cef_download_interrupt_reason_t:
        """
        Returns the most recent interrupt reason.
        """

    def GetCurrentSpeed(self, /) -> int:
        """
        Returns a simple speed estimate in bytes/s.
        """

    def GetPercentComplete(self, /) -> int:
        """
        Returns the rough percent complete or -1 if the receive total size is
        unknown.
        """

    def GetTotalBytes(self, /) -> int:
        """
        Returns the total number of bytes.
        """

    def GetReceivedBytes(self, /) -> int:
        """
        Returns the number of received bytes.
        """

    def GetStartTime(self, /) -> CefBaseTime:
        """
        Returns the time that the download started.
        """

    def GetEndTime(self, /) -> CefBaseTime:
        """
        Returns the time that the download ended.
        """

    def GetFullPath(self, /) -> str:
        """
        Returns the full path to the downloaded or downloading file.
        """

    def GetId(self, /) -> int:
        """
        Returns the unique identifier for this download.
        """

    def GetURL(self, /) -> str:
        """
        Returns the URL.
        """

    def GetOriginalUrl(self, /) -> str:
        """
        Returns the original URL before any redirections.
        """

    def GetSuggestedFileName(self, /) -> str:
        """
        Returns the suggested file name.
        """

    def GetContentDisposition(self, /) -> str:
        """
        Returns the content disposition.
        """

    def GetMimeType(self, /) -> str:
        """
        Returns the mime type.
        """
