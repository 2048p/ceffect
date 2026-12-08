# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..views.cef_layout import CefLayout
from ..views.cef_view import CefView

class CefBoxLayout(CefLayout):
    """
    A Layout manager that arranges child views vertically or horizontally in a
    side-by-side fashion with spacing around and between the child views. The
    child views are always sized according to their preferred size. If the
    host's bounds provide insufficient space, child views will be clamped.
    Excess space will not be distributed. Methods must be called on the browser
    process UI thread unless otherwise indicated.
    """

    def SetFlexForView(self, view: CefView, flex: int, /) -> None:
        """
        Set the flex weight for the given |view|. Using the preferred size as
        the basis, free space along the main axis is distributed to views in the
        ratio of their flex weights. Similarly, if the views will overflow the
        parent, space is subtracted in these ratios. A flex of 0 means this view
        is not resized. Flex values must not be negative.
        """

    def ClearFlexForView(self, view: CefView, /) -> None:
        """
        Clears the flex for the given |view|, causing it to use the default flex
        specified via CefBoxLayoutSettings.default_flex.
        """
