# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_shared_memory_region import CefSharedMemoryRegion
from .cef_values import CefListValue
from .internal.cef_types import cef_process_id_t

class CefProcessMessage:
    """
    Class representing a message. Can be used on any process and thread.
    """

    @staticmethod
    def Create(name: str, /) -> CefProcessMessage | None:
        """
        Create a new CefProcessMessage object with the specified name.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. Do not call any other methods if
        this function returns false.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the values of this object are read-only. Some APIs may
        expose read-only objects.
        """

    def Copy(self, /) -> CefProcessMessage | None:
        """
        Returns a writable copy of this object.
        Returns nullptr when message contains a shared memory region.
        """

    def GetName(self, /) -> str:
        """
        Returns the message name.
        """

    def GetArgumentList(self, /) -> CefListValue | None:
        """
        Returns the list of arguments.
        Returns nullptr when message contains a shared memory region.
        """

    def GetSharedMemoryRegion(self, /) -> CefSharedMemoryRegion | None:
        """
        Returns the shared memory region.
        Returns nullptr when message contains an argument list.
        """

CefProcessId: TypeAlias = cef_process_id_t
