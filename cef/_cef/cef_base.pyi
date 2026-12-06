# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefBaseRefCounted:
    """
    All ref-counted framework classes must extend this class.
    """

    def __init__(self, /) -> None: ...
    def HasOneRef(self, /) -> bool:
        """
        Returns true if the reference count is 1.
        """

    def HasAtLeastOneRef(self, /) -> bool:
        """
        Returns true if the reference count is at least 1.
        """
