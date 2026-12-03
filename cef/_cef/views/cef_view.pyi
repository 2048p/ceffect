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

    def IsDrawn(self, /) -> bool:
        """
        Returns whether this View is visible and drawn in a Window. A view is
        drawn if it and all parent views are visible. If this View is a Window
        then calling this method is equivalent to calling IsVisible(). Otherwise,
        to determine if the containing Window is visible to the user on-screen
        call IsVisible() on the Window.
        """

    def SetEnabled(self, enabled: bool, /) -> None:
        """
        Set whether this View is enabled. A disabled View does not receive
        keyboard or mouse inputs. If |enabled| differs from the current value the
        View will be repainted. Also, clears focus if the focused View is
        disabled.
        """

    def IsEnabled(self, /) -> bool:
        """
        Returns whether this View is enabled.
        """

    def SetFocusable(self, focusable: bool, /) -> None:
        """
        Sets whether this View is capable of taking focus. It will clear focus if
        the focused View is set to be non-focusable. This is false by default so
        that a View used as a container does not get the focus.
        """

    def IsFocusable(self, /) -> bool:
        """
        Returns true if this View is focusable, enabled and drawn.
        """

    def IsAccessibilityFocusable(self, /) -> bool:
        """
        Return whether this View is focusable when the user requires full keyboard
        access, even though it may not be normally focusable.
        """

    def HasFocus(self, /) -> bool:
        """
        Returns true if this View has focus in the context of the containing
        Window. Check both this method and CefWindow::IsActive to determine global
        keyboard focus.
        """

    def RequestFocus(self, /) -> None:
        """
        Request focus for this View in the context of the containing Window. If
        this View is focusable it will become the focused View. Any focus changes
        while a Window is not active may be applied after that Window next becomes
        active.
        """

    def SetBackgroundColor(self, color: int, /) -> None:
        """
        Sets the background color for this View. The background color will be
        automatically reset when CefViewDelegate::OnThemeChanged is called.
        """

    def GetBackgroundColor(self, /) -> int:
        """
        Returns the background color for this View. If the background color is
        unset then the current `GetThemeColor(CEF_ColorPrimaryBackground)` value
        will be returned. If this View belongs to an overlay (created with
        CefWindow::AddOverlayView), and the background color is unset, then a
        value of transparent (0) will be returned.
        """

    def GetThemeColor(self, color_id: int, /) -> int:
        """
        Returns the current theme color associated with |color_id|, or the
        placeholder color (red) if unset. See cef_color_ids.h for standard ID
        values. Standard colors can be overridden and custom colors can be added
        using CefWindow::SetThemeColor.
        """

    def ConvertPointToScreen(self, point: CefPoint, /) -> bool:
        """
        Convert |point| from this View's coordinate system to DIP screen
        coordinates. This View must belong to a Window when calling this method.
        Returns true if the conversion is successful or false otherwise. Use
        CefDisplay::ConvertPointToPixels() after calling this method if further
        conversion to display-specific pixel coordinates is desired.
        """

    def ConvertPointFromScreen(self, point: CefPoint, /) -> bool:
        """
        Convert |point| to this View's coordinate system from DIP screen
        coordinates. This View must belong to a Window when calling this method.
        Returns true if the conversion is successful or false otherwise. Use
        CefDisplay::ConvertPointFromPixels() before calling this method if
        conversion from display-specific pixel coordinates is necessary.
        """

    def ConvertPointToWindow(self, point: CefPoint, /) -> bool:
        """
        Convert |point| from this View's coordinate system to that of the Window.
        This View must belong to a Window when calling this method. Returns true
        if the conversion is successful or false otherwise.
        """

    def ConvertPointFromWindow(self, point: CefPoint, /) -> bool:
        """
        Convert |point| to this View's coordinate system from that of the Window.
        This View must belong to a Window when calling this method. Returns true
        if the conversion is successful or false otherwise.
        """

    def ConvertPointToView(self, view: CefView | None, point: CefPoint, /) -> bool:
        """
        Convert |point| from this View's coordinate system to that of |view|.
        |view| needs to be in the same Window but not necessarily the same view
        hierarchy. Returns true if the conversion is successful or false
        otherwise.
        """

    def ConvertPointFromView(self, view: CefView | None, point: CefPoint, /) -> bool:
        """
        Convert |point| to this View's coordinate system from that |view|. |view|
        needs to be in the same Window but not necessarily the same view
        hierarchy. Returns true if the conversion is successful or false
        otherwise.
        """
