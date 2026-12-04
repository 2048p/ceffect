# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types_wrappers import CefPoint, CefRect

class CefDisplay:
    """
    This class typically, but not always, corresponds to a physical display
    connected to the system. A fake Display may exist on a headless system, or a
    Display may correspond to a remote, virtual display. All size and position
    values are in density independent pixel (DIP) coordinates unless otherwise
    indicated. Methods must be called on the browser process UI thread unless
    otherwise indicated.

    For details on coordinate systems and usage see
    https://chromiumembedded.github.io/cef/general_usage#coordinate-systems
    """

    @staticmethod
    def GetPrimaryDisplay() -> CefDisplay:
        """
        Returns the primary Display.
        """

    @staticmethod
    def GetDisplayNearestPoint(point: CefPoint, input_pixel_coords: bool, /) -> CefDisplay:
        """
        Returns the Display nearest |point|. Set |input_pixel_coords| to true if
        |point| is in pixel screen coordinates instead of DIP screen coordinates.
        """

    @staticmethod
    def GetDisplayMatchingBounds(bounds: CefRect, input_pixel_coords: bool, /) -> CefDisplay:
        """
        Returns the Display that most closely intersects |bounds|.  Set
        |input_pixel_coords| to true if |bounds| is in pixel screen coordinates
        instead of DIP screen coordinates.
        """

    @staticmethod
    def GetDisplayCount() -> int:
        """
        Returns the total number of Displays. Mirrored displays are excluded; this
        method is intended to return the number of distinct, usable displays.
        """

    @staticmethod
    def GetAllDisplays(displays: list[CefDisplay], /) -> None:
        """
        Returns all Displays. Mirrored displays are excluded; this method is
        intended to return distinct, usable displays.
        """

    @staticmethod
    def ConvertScreenPointToPixels(point: CefPoint, /) -> CefPoint:
        """
        Convert |point| from DIP screen coordinates to pixel screen coordinates.
        This method is only used on Windows.
        """

    @staticmethod
    def ConvertScreenPointFromPixels(point: CefPoint, /) -> CefPoint:
        """
        Convert |point| from pixel screen coordinates to DIP screen coordinates.
        This method is only used on Windows.
        """

    @staticmethod
    def ConvertScreenRectToPixels(rect: CefRect, /) -> CefRect:
        """
        Convert |rect| from DIP screen coordinates to pixel screen coordinates.
        This method is only used on Windows.
        """

    @staticmethod
    def ConvertScreenRectFromPixels(rect: CefRect, /) -> CefRect:
        """
        Convert |rect| from pixel screen coordinates to DIP screen coordinates.
        This method is only used on Windows.
        """

    def GetID(self, /) -> int:
        """
        Returns the unique identifier for this Display.
        """

    def GetDeviceScaleFactor(self, /) -> float:
        """
        Returns this Display's device pixel scale factor. This specifies how much
        the UI should be scaled when the actual output has more pixels than
        standard displays (which is around 100~120dpi). The potential return
        values differ by platform. Windowed browsers with 1.0 zoom will have a
        JavaScript `window.devicePixelRatio` value matching the associated
        Display's GetDeviceScaleFactor() value.
        """

    def ConvertPointToPixels(self, point: CefPoint, /) -> None:
        """
        Convert |point| from DIP coordinates to pixel coordinates using this
        Display's device scale factor.
        """

    def ConvertPointFromPixels(self, point: CefPoint, /) -> None:
        """
        Convert |point| from pixel coordinates to DIP coordinates using this
        Display's device scale factor.
        """

    def GetBounds(self, /) -> CefRect:
        """
        Returns this Display's bounds in DIP screen coordinates. This is the full
        size of the display.
        """

    def GetWorkArea(self, /) -> CefRect:
        """
        Returns this Display's work area in DIP screen coordinates. This excludes
        areas of the display that are occupied with window manager toolbars, etc.
        """

    def GetRotation(self, /) -> int:
        """
        Returns this Display's rotation in degrees.
        """
