# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types_wrappers import CefRect
from ..views.cef_view import CefView
from ..views.cef_view_delegate import CefViewDelegate

class CefScrollView(CefView):
    """
    A ScrollView will show horizontal and/or vertical scrollbars when necessary
    based on the size of the attached content view. Methods must be called on
    the browser process UI thread unless otherwise indicated.
    """

    @staticmethod
    def CreateScrollView(delegate: CefViewDelegate | None, /) -> CefScrollView:
        """
        Create a new ScrollView.
        """

    def SetContentView(self, view: CefView, /) -> None:
        """
        Set the content View. The content View must have a specified size (e.g.
        via CefView::SetBounds or CefViewDelegate::GetPreferredSize).
        """

    def GetContentView(self, /) -> CefView | None:
        """
        Returns the content View.
        """

    def GetVisibleContentRect(self, /) -> CefRect:
        """
        Returns the visible region of the content View.
        """

    def HasHorizontalScrollbar(self, /) -> bool:
        """
        Returns true if the horizontal scrollbar is currently showing.
        """

    def GetHorizontalScrollbarHeight(self, /) -> int:
        """
        Returns the height of the horizontal scrollbar.
        """

    def HasVerticalScrollbar(self, /) -> bool:
        """
        Returns true if the vertical scrollbar is currently showing.
        """

    def GetVerticalScrollbarWidth(self, /) -> int:
        """
        Returns the width of the vertical scrollbar.
        """
