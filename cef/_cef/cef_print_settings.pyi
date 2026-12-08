# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .internal.cef_types import cef_color_model_t, cef_duplex_mode_t
from .internal.cef_types_wrappers import CefRange, CefRect, CefSize

class CefPrintSettings:
    """
    Class representing print settings.
    """

    ColorModel: TypeAlias = cef_color_model_t
    DuplexMode: TypeAlias = cef_duplex_mode_t
    PageRangeList: TypeAlias = list[CefRange]

    @staticmethod
    def Create() -> CefPrintSettings:
        """
        Create a new CefPrintSettings object.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. Do not call any other methods if
        this function returns false.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the values of this object are read-only. Some APIs may
        expose read-only objects.
        """

    def SetOrientation(self, landscape: bool, /) -> None:
        """
        Set the page orientation.
        """

    def IsLandscape(self, /) -> bool:
        """
        Returns true if the orientation is landscape.
        """

    def SetPrinterPrintableArea(
        self, physical_size_device_units: CefSize, printable_area_device_units: CefRect, landscape_needs_flip: bool, /
    ) -> None:
        """
        Set the printer printable area in device units.
        Some platforms already provide flipped area. Set |landscape_needs_flip|
        to false on those platforms to avoid double flipping.
        """

    def SetDeviceName(self, name: str, /) -> None:
        """
        Set the device name.
        """

    def GetDeviceName(self, /) -> str:
        """
        Get the device name.
        """

    def SetDPI(self, dpi: int, /) -> None:
        """
        Set the DPI (dots per inch).
        """

    def GetDPI(self, /) -> int:
        """
        Get the DPI (dots per inch).
        """

    def SetPageRanges(self, ranges: PageRangeList, /) -> None:
        """
        Set the page ranges.
        """

    def GetPageRangesCount(self, /) -> int:
        """
        Returns the number of page ranges that currently exist.
        """

    def GetPageRanges(self, ranges: PageRangeList, /) -> None:
        """
        Retrieve the page ranges.
        """

    def SetSelectionOnly(self, selection_only: bool, /) -> None:
        """
        Set whether only the selection will be printed.
        """

    def IsSelectionOnly(self, /) -> bool:
        """
        Returns true if only the selection will be printed.
        """

    def SetCollate(self, collate: bool, /) -> None:
        """
        Set whether pages will be collated.
        """

    def WillCollate(self, /) -> bool:
        """
        Returns true if pages will be collated.
        """

    def SetColorModel(self, model: ColorModel, /) -> None:
        """
        Set the color model.
        """

    def GetColorModel(self, /) -> ColorModel:
        """
        Get the color model.
        """

    def SetCopies(self, copies: int, /) -> None:
        """
        Set the number of copies.
        """

    def GetCopies(self, /) -> int:
        """
        Get the number of copies.
        """

    def SetDuplexMode(self, mode: DuplexMode, /) -> None:
        """
        Set the duplex mode.
        """

    def GetDuplexMode(self, /) -> DuplexMode:
        """
        Get the duplex mode.
        """
