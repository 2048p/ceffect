# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing_extensions import Buffer

class CefReadHandler:
    """
    Interface the client can implement to provide a custom stream reader. The
    methods of this class may be called on any thread.
    """

    def __init__(self, /) -> None: ...
    def Read(self, ptr: memoryview, size: int, n: int, /) -> int:
        """
        Read raw binary data.
        """

    def Seek(self, offset: int, whence: int, /) -> int:
        """
        Seek to the specified offset position. |whence| may be any one of
        SEEK_CUR, SEEK_END or SEEK_SET. Return zero on success and non-zero on
        failure.
        """

    def Tell(self, /) -> int:
        """
        Return the current offset position.
        """

    def Eof(self, /) -> int:
        """
        Return non-zero if at end of file.
        """

    def MayBlock(self, /) -> bool:
        """
        Return true if this handler performs work like accessing the file system
        which may block. Used as a hint for determining the thread to access the
        handler from.
        """

class CefStreamReader:
    """
    Class used to read data from a stream. The methods of this class may be
    called on any thread.
    """

    @staticmethod
    def CreateForFile(fileName: str, /) -> CefStreamReader | None:
        """
        Create a new CefStreamReader object from a file.
        """

    @staticmethod
    def CreateForData(data: Buffer, size: int, /) -> CefStreamReader | None:
        """
        Create a new CefStreamReader object from data.
        """

    @staticmethod
    def CreateForHandler(handler: CefReadHandler | None, /) -> CefStreamReader | None:
        """
        Create a new CefStreamReader object from a custom handler.
        """

    def Read(self, ptr: Buffer, size: int, n: int, /) -> int:
        """
        Read raw binary data.
        """

    def Seek(self, offset: int, whence: int, /) -> int:
        """
        Seek to the specified offset position. |whence| may be any one of
        SEEK_CUR, SEEK_END or SEEK_SET. Returns zero on success and non-zero on
        failure.
        """

    def Tell(self, /) -> int:
        """
        Return the current offset position.
        """

    def Eof(self, /) -> int:
        """
        Return non-zero if at end of file.
        """

    def MayBlock(self, /) -> bool:
        """
        Returns true if this reader performs work like accessing the file system
        which may block. Used as a hint for determining the thread to access the
        reader from.
        """

class CefWriteHandler:
    """
    Interface the client can implement to provide a custom stream writer. The
    methods of this class may be called on any thread.
    """

    def __init__(self, /) -> None: ...
    def Write(self, ptr: memoryview, size: int, n: int, /) -> int:
        """
        Write raw binary data.
        """

    def Seek(self, offset: int, whence: int, /) -> int:
        """
        Seek to the specified offset position. |whence| may be any one of
        SEEK_CUR, SEEK_END or SEEK_SET. Return zero on success and non-zero on
        failure.
        """

    def Tell(self, /) -> int:
        """
        Return the current offset position.
        """

    def Flush(self, /) -> int:
        """
        Flush the stream.
        """

    def MayBlock(self, /) -> bool:
        """
        Return true if this handler performs work like accessing the file system
        which may block. Used as a hint for determining the thread to access the
        handler from.
        """

class CefStreamWriter:
    """
    Class used to write data to a stream. The methods of this class may be
    called on any thread.
    """

    @staticmethod
    def CreateForFile(fileName: str, /) -> CefStreamWriter | None:
        """
        Create a new CefStreamWriter object for a file.
        """

    @staticmethod
    def CreateForHandler(handler: CefWriteHandler | None, /) -> CefStreamWriter | None:
        """
        Create a new CefStreamWriter object for a custom handler.
        """

    def Write(self, ptr: Buffer, size: int, n: int, /) -> int:
        """
        Write raw binary data.
        """

    def Seek(self, offset: int, whence: int, /) -> int:
        """
        Seek to the specified offset position. |whence| may be any one of
        SEEK_CUR, SEEK_END or SEEK_SET. Returns zero on success and non-zero on
        failure.
        """

    def Tell(self, /) -> int:
        """
        Return the current offset position.
        """

    def Flush(self, /) -> int:
        """
        Flush the stream.
        """

    def MayBlock(self, /) -> bool:
        """
        Returns true if this writer performs work like accessing the file system
        which may block. Used as a hint for determining the thread to access the
        writer from.
        """
