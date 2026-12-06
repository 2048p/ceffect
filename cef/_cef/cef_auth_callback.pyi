# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefAuthCallback:
    """
    Callback interface used for asynchronous continuation of authentication
    requests.
    """

    def Continue(self, username: str, password: str, /) -> None:
        """
        Continue the authentication request.
        """

    def Cancel(self, /) -> None:
        """
        Cancel the authentication request.
        """
