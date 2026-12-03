# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefCallback:
    """
    Generic callback interface used for asynchronous continuation.
    """

    def Continue(self, /) -> None:
        """
        Continue processing.
        """

    def Cancel(self, /) -> None:
        """
        Cancel processing.
        """

class CefCompletionCallback:
    """
    Generic callback interface used for asynchronous completion.
    """

    def __init__(self, /) -> None: ...
    def OnComplete(self, /) -> None:
        """
        Method that will be called once the task is complete.
        """
