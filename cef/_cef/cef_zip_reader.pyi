# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_stream import CefStreamReader
from .internal.cef_time_wrappers import CefBaseTime

class CefZipReader:
    """
    Class that supports the reading of zip archives via the zlib unzip API.
    The methods of this class should only be called on the thread that creates
    the object.
    """

    @staticmethod
    def Create(stream: CefStreamReader, /) -> CefZipReader | None:
        """
        Create a new CefZipReader object. The returned object's methods can only
        be called from the thread that created the object.
        """

    def MoveToFirstFile(self, /) -> bool:
        """
        Moves the cursor to the first file in the archive. Returns true if the
        cursor position was set successfully.
        """

    def MoveToNextFile(self, /) -> bool:
        """
        Moves the cursor to the next file in the archive. Returns true if the
        cursor position was set successfully.
        """

    def MoveToFile(self, fileName: str, caseSensitive: bool, /) -> bool:
        """
        Moves the cursor to the specified file in the archive. If |caseSensitive|
        is true then the search will be case sensitive. Returns true if the cursor
        position was set successfully.
        """

    def Close(self, /) -> bool:
        """
        Closes the archive. This should be called directly to ensure that cleanup
        occurs on the correct thread.
        """

    def GetFileName(self, /) -> str:
        """
        Returns the name of the file.
        """

    def GetFileSize(self, /) -> int:
        """
        Returns the uncompressed size of the file.
        """

    def GetFileLastModified(self, /) -> CefBaseTime:
        """
        Returns the last modified timestamp for the file.
        """

    def OpenFile(self, password: str, /) -> bool:
        """
        Opens the file for reading of uncompressed data. A read password may
        optionally be specified.
        """

    def CloseFile(self, /) -> bool:
        """
        Closes the file.
        """

    def ReadFile(self, buffer: memoryview, bufferSize: int, /) -> int:
        """
        Read uncompressed file contents into the specified buffer. Returns < 0 if
        an error occurred, 0 if at the end of file, or the number of bytes read.
        """

    def Tell(self, /) -> int:
        """
        Returns the current offset in the uncompressed file contents.
        """

    def Eof(self, /) -> bool:
        """
        Returns true if at end of the file contents.
        """
