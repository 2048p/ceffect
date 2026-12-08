# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..views.cef_box_layout import CefBoxLayout
from ..views.cef_fill_layout import CefFillLayout

class CefLayout:
    """
    A Layout handles the sizing of the children of a Panel according to
    implementation-specific heuristics. Methods must be called on the browser
    process UI thread unless otherwise indicated.
    """

    def AsBoxLayout(self, /) -> CefBoxLayout | None:
        """
        Returns this Layout as a BoxLayout or NULL if this is not a BoxLayout.
        """

    def AsFillLayout(self, /) -> CefFillLayout | None:
        """
        Returns this Layout as a FillLayout or NULL if this is not a FillLayout.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this Layout is valid.
        """
