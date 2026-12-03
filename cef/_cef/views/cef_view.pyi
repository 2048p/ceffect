# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types_wrappers import CefInsets, CefPoint, CefRect, CefSize
from ..views.cef_browser_view import CefBrowserView
from ..views.cef_panel import CefPanel
from ..views.cef_view_delegate import CefViewDelegate
from ..views.cef_window import CefWindow

class CefView:
    """
    A View is a rectangle within the views View hierarchy. It is the base class
    for all Views. All size and position values are in density independent
    pixels (DIP) unless otherwise indicated. Methods must be called on the
    browser process UI thread unless otherwise indicated.
    """

    def AsBrowserView(self, /) -> CefBrowserView | None:
        """
        Returns this View as a BrowserView or NULL if this is not a BrowserView.
        """

    def AsPanel(self, /) -> CefPanel | None:
        """
        Returns this View as a Panel or NULL if this is not a Panel.
        """

    def GetTypeString(self, /) -> str:
        """
        Returns the type of this View as a string. Used primarily for testing
        purposes.
        """

    def ToString(self, include_children: bool, /) -> str:
        """
        Returns a string representation of this View which includes the type and
        various type-specific identifying attributes. If |include_children| is
        true any child Views will also be included. Used primarily for testing
        purposes.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this View is valid.
        """

    def IsAttached(self, /) -> bool:
        """
        Returns true if this View is currently attached to another View. A View
        can only be attached to one View at a time.
        """

    def IsSame(self, that: CefView | None, /) -> bool:
        """
        Returns true if this View is the same as |that| View.
        """

    def GetDelegate(self, /) -> CefViewDelegate | None:
        """
        Returns the delegate associated with this View, if any.
        """

    def GetWindow(self, /) -> CefWindow | None:
        """
        Returns the top-level Window hosting this View, if any.
        """

    def GetID(self, /) -> int:
        """
        Returns the ID for this View.
        """

    def SetID(self, id: int, /) -> None:
        """
        Sets the ID for this View. ID should be unique within the subtree that you
        intend to search for it. 0 is the default ID for views.
        """

    def GetGroupID(self, /) -> int:
        """
        Returns the group id of this View, or -1 if not set.
        """

    def SetGroupID(self, group_id: int, /) -> None:
        """
        A group id is used to tag Views which are part of the same logical group.
        Focus can be moved between views with the same group using the arrow keys.
        The group id is immutable once it's set.
        """

    def GetParentView(self, /) -> CefView | None:
        """
        Returns the View that contains this View, if any.
        """

    def GetViewForID(self, id: int, /) -> CefView | None:
        """
        Recursively descends the view tree starting at this View, and returns the
        first child that it encounters with the given ID. Returns NULL if no
        matching child view is found.
        """

    def SetBounds(self, bounds: CefRect, /) -> None:
        """
        Sets the bounds (size and position) of this View. |bounds| is in parent
        coordinates, or DIP screen coordinates if there is no parent.
        """

    def GetBounds(self, /) -> CefRect:
        """
        Returns the bounds (size and position) of this View in parent coordinates,
        or DIP screen coordinates if there is no parent.
        """

    def GetBoundsInScreen(self, /) -> CefRect:
        """
        Returns the bounds (size and position) of this View in DIP screen
        coordinates.
        """

    def SetSize(self, size: CefSize, /) -> None:
        """
        Sets the size of this View without changing the position. |size| in
        parent coordinates, or DIP screen coordinates if there is no parent.
        """

    def GetSize(self, /) -> CefSize:
        """
        Returns the size of this View in parent coordinates, or DIP screen
        coordinates if there is no parent.
        """

    def SetPosition(self, position: CefPoint, /) -> None:
        """
        Sets the position of this View without changing the size. |position| is in
        parent coordinates, or DIP screen coordinates if there is no parent.
        """

    def GetPosition(self, /) -> CefPoint:
        """
        Returns the position of this View. Position is in parent coordinates, or
        DIP screen coordinates if there is no parent.
        """

    def SetInsets(self, insets: CefInsets, /) -> None:
        """
        Sets the insets for this View. |insets| is in parent coordinates, or DIP
        screen coordinates if there is no parent.
        """

    def GetInsets(self, /) -> CefInsets:
        """
        Returns the insets for this View in parent coordinates, or DIP screen
        coordinates if there is no parent.
        """

    def GetPreferredSize(self, /) -> CefSize:
        """
        Returns the size this View would like to be if enough space is available.
        Size is in parent coordinates, or DIP screen coordinates if there is no
        parent.
        """

    def SizeToPreferredSize(self, /) -> None:
        """
        Size this View to its preferred size. Size is in parent coordinates, or
        DIP screen coordinates if there is no parent.
        """

    def GetMinimumSize(self, /) -> CefSize:
        """
        Returns the minimum size for this View. Size is in parent coordinates, or
        DIP screen coordinates if there is no parent.
        """

    def GetMaximumSize(self, /) -> CefSize:
        """
        Returns the maximum size for this View. Size is in parent coordinates, or
        DIP screen coordinates if there is no parent.
        """

    def GetHeightForWidth(self, width: int, /) -> int:
        """
        Returns the height necessary to display this View with the provided width.
        """

    def InvalidateLayout(self, /) -> None:
        """
        Indicate that this View and all parent Views require a re-layout. This
        ensures the next call to Layout() will propagate to this View even if the
        bounds of parent Views do not change.
        """

    def SetVisible(self, visible: bool, /) -> None:
        """
        Sets whether this View is visible. Windows are hidden by default and other
        views are visible by default. This View and any parent views must be set
        as visible for this View to be drawn in a Window. If this View is set as
        hidden then it and any child views will not be drawn and, if any of those
        views currently have focus, then focus will also be cleared. Painting is
        scheduled as needed. If this View is a Window then calling this method is
        equivalent to calling the Window Show() and Hide() methods.
        """

    def IsVisible(self, /) -> bool:
        """
        Returns whether this View is visible. A view may be visible but still not
        drawn in a Window if any parent views are hidden. If this View is a Window
        then a return value of true indicates that this Window is currently
        visible to the user on-screen. If this View is not a Window then call
        IsDrawn() to determine whether this View and all parent views are visible
        and will be drawn.
        """

