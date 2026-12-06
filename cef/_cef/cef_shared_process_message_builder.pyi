# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_process_message import CefProcessMessage

class CefSharedProcessMessageBuilder:
    """
    Class that builds a CefProcessMessage containing a shared memory region.
    This class is not thread-safe but may be used exclusively on a different
    thread from the one which constructed it.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...
    @staticmethod
    def Create(name: str, byte_size: int, /) -> CefSharedProcessMessageBuilder | None:
        """
        Creates a new CefSharedProcessMessageBuilder with the specified |name| and
        shared memory region of specified |byte_size|.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if the builder is valid.
        """

    def Size(self, /) -> int:
        """
        Returns the size of the shared memory region in bytes. Returns 0 for
        invalid instances.
        """

    def Memory(self, /) -> memoryview | None:
        """
        Returns the pointer to the writable memory. Returns nullptr for invalid
        instances. The returned pointer is only valid for the life span of this
        object.
        """

    def Build(self, /) -> CefProcessMessage | None:
        """
        Creates a new CefProcessMessage from the data provided to the builder.
        Returns nullptr for invalid instances. Invalidates the builder instance.
        """
