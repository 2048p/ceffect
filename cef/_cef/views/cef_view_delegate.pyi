# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types_wrappers import CefRect, CefSize
from ..views.cef_view import CefView

class CefViewDelegate:
    """
    Implement this interface to handle view events. All size and position values
    are in density independent pixels (DIP) unless otherwise indicated. The
    methods of this class will be called on the browser process UI thread unless
    otherwise indicated.
    """

    def __init__(self, /) -> None: ...
    def GetPreferredSize(self, view: CefView, /) -> CefSize:
        """
        Return the preferred size for |view|. The Layout will use this information
        to determine the display size.
        """

    def GetMinimumSize(self, view: CefView, /) -> CefSize:
        """
        Return the minimum size for |view|.
        """

    def GetMaximumSize(self, view: CefView, /) -> CefSize:
        """
        Return the maximum size for |view|.
        """

    def GetHeightForWidth(self, view: CefView, width: int, /) -> int:
        """
        Return the height necessary to display |view| with the provided |width|.
        If not specified the result of GetPreferredSize().height will be used by
        default. Override if |view|'s preferred height depends upon the width
        (for example, with Labels).
        """

    def OnParentViewChanged(self, view: CefView, added: bool, parent: CefView, /) -> None:
        """
        Called when the parent of |view| has changed. If |view| is being added to
        |parent| then |added| will be true. If |view| is being removed from
        |parent| then |added| will be false. If |view| is being reparented the
        remove notification will be sent before the add notification. Do not
        modify the view hierarchy in this callback.
        """

    def OnChildViewChanged(self, view: CefView, added: bool, child: CefView, /) -> None:
        """
        Called when a child of |view| has changed. If |child| is being added to
        |view| then |added| will be true. If |child| is being removed from |view|
        then |added| will be false. If |child| is being reparented the remove
        notification will be sent to the old parent before the add notification is
        sent to the new parent. Do not modify the view hierarchy in this callback.
        """

    def OnWindowChanged(self, view: CefView, added: bool, /) -> None:
        """
        Called when |view| is added or removed from the CefWindow.
        """

    def OnLayoutChanged(self, view: CefView, new_bounds: CefRect, /) -> None:
        """
        Called when the layout of |view| has changed.
        """

    def OnFocus(self, view: CefView, /) -> None:
        """
        Called when |view| gains focus.
        """

    def OnBlur(self, view: CefView, /) -> None:
        """
        Called when |view| loses focus.
        """

    def OnThemeChanged(self, view: CefView, /) -> None:
        """
        Called when the theme for |view| has changed, after the new theme colors
        have already been applied. Views are notified via the component hierarchy
        in depth-first reverse order (children before parents).

        This will be called in the following cases:

        1. When |view|, or a parent of |view|, is added to a Window.
        2. When the native/OS or Chrome theme changes for the Window that contains
           |view|. See CefWindowDelegate::OnThemeColorsChanged documentation.
        3. When the client explicitly calls CefWindow::ThemeChanged on the Window
           that contains |view|.

        Optionally use this callback to override the new per-View theme colors by
        calling CefView::SetBackgroundColor or the appropriate component-specific
        method. See CefWindow::SetThemeColor documentation for how to customize
        additional Window theme colors.
        """
