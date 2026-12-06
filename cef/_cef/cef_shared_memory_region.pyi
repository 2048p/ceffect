# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefSharedMemoryRegion:
    """
    Class that wraps platform-dependent share memory region mapping.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...
    def IsValid(self, /) -> bool:
        """
        Returns true if the mapping is valid.
        """

    def Size(self, /) -> int:
        """
        Returns the size of the mapping in bytes. Returns 0 for invalid instances.
        """

    def Memory(self, /) -> memoryview | None:
        """
        Returns the pointer to the memory. Returns nullptr for invalid instances.
        The returned pointer is only valid for the life span of this object.
        """
