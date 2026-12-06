# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefStringVisitor:
    """
    Implement this interface to receive string values asynchronously.
    """

    def __init__(self, /) -> None: ...
    def Visit(self, string: str, /) -> None:
        """
        Method that will be executed.
        """
