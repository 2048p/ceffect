# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types import CefBoxLayoutSettings
from ..views.cef_box_layout import CefBoxLayout
from ..views.cef_fill_layout import CefFillLayout
from ..views.cef_layout import CefLayout
from ..views.cef_panel_delegate import CefPanelDelegate
from ..views.cef_view import CefView
from ..views.cef_window import CefWindow

class CefPanel(CefView):
    """
    A Panel is a container in the views hierarchy that can contain other Views
    as children. Methods must be called on the browser process UI thread unless
    otherwise indicated.
    """

    @staticmethod
    def CreatePanel(delegate: CefPanelDelegate | None, /) -> CefPanel:
        """
        Create a new Panel.
        """

    def AsWindow(self, /) -> CefWindow | None:
        """
        Returns this Panel as a Window or NULL if this is not a Window.
        """

    def SetToFillLayout(self, /) -> CefFillLayout:
        """
        Set this Panel's Layout to FillLayout and return the FillLayout object.
        """

    def SetToBoxLayout(self, settings: CefBoxLayoutSettings, /) -> CefBoxLayout:
        """
        Set this Panel's Layout to BoxLayout and return the BoxLayout object.
        """

    def GetLayout(self, /) -> CefLayout | None:
        """
        Get the Layout.
        """

    def Layout(self, /) -> None:
        """
        Lay out the child Views (set their bounds based on sizing heuristics
        specific to the current Layout).
        """

    def AddChildView(self, view: CefView | None, /) -> None:
        """
        Add a child View.
        """

    def AddChildViewAt(self, view: CefView | None, index: int, /) -> None:
        """
        Add a child View at the specified |index|. If |index| matches the result
        of GetChildCount() then the View will be added at the end.
        """

    def ReorderChildView(self, view: CefView | None, index: int, /) -> None:
        """
        Move the child View to the specified |index|. A negative value for |index|
        will move the View to the end.
        """

    def RemoveChildView(self, view: CefView | None, /) -> None:
        """
        Remove a child View. The View can then be added to another Panel.
        """

    def RemoveAllChildViews(self, /) -> None:
        """
        Remove all child Views. The removed Views will be deleted if the client
        holds no references to them.
        """

    def GetChildViewCount(self, /) -> int:
        """
        Returns the number of child Views.
        """

    def GetChildViewAt(self, index: int, /) -> CefView | None:
        """
        Returns the child View at the specified |index|.
        """
