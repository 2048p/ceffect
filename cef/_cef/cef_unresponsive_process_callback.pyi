# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefUnresponsiveProcessCallback:
    """
    Callback interface for asynchronous handling of an unresponsive process.
    """

    def Wait(self, /) -> None:
        """
        Reset the timeout for the unresponsive process.
        """

    def Terminate(self, /) -> None:
        """
        Terminate the unresponsive process.
        """
