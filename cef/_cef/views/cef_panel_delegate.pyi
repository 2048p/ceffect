# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..views.cef_view_delegate import CefViewDelegate

class CefPanelDelegate(CefViewDelegate):
    """
    Implement this interface to handle Panel events. The methods of this class
    will be called on the browser process UI thread unless otherwise indicated.
    """

    def __init__(self, /) -> None: ...
