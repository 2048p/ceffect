# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

from typing_extensions import Buffer

from .cef_values import CefBinaryValue
from .internal.cef_types import cef_alpha_type_t
from .internal.cef_types_color import cef_color_type_t

class CefImage:
    """
    Container for a single image represented at different scale factors. All
    image representations should be the same size in density independent pixel
    (DIP) units. For example, if the image at scale factor 1.0 is 100x100 pixels
    then the image at scale factor 2.0 should be 200x200 pixels -- both images
    will display with a DIP size of 100x100 units. The methods of this class can
    be called on any browser process thread.
    """

    @staticmethod
    def CreateImage() -> CefImage:
        """
        Create a new CefImage. It will initially be empty. Use the Add*() methods
        to add representations at different scale factors.
        """

    def IsEmpty(self, /) -> bool:
        """
        Returns true if this Image is empty.
        """

    def IsSame(self, that: CefImage, /) -> bool:
        """
        Returns true if this Image and |that| Image share the same underlying
        storage. Will also return true if both images are empty.
        """

    def AddBitmap(
        self,
        scale_factor: float,
        pixel_width: int,
        pixel_height: int,
        color_type: cef_color_type_t,
        alpha_type: cef_alpha_type_t,
        pixel_data: Buffer,
        pixel_data_size: int,
        /,
    ) -> bool:
        """
        Add a bitmap image representation for |scale_factor|. Only 32-bit
        RGBA/BGRA formats are supported. |pixel_width| and |pixel_height| are the
        bitmap representation size in pixel coordinates. |pixel_data| is the array
        of pixel data and should be |pixel_width| x |pixel_height| x 4 bytes in
        size. |color_type| and |alpha_type| values specify the pixel format.
        """

    def AddPNG(self, scale_factor: float, png_data: Buffer, png_data_size: int, /) -> bool:
        """
        Add a PNG image representation for |scale_factor|. |png_data| is the image
        data of size |png_data_size|. Any alpha transparency in the PNG data will
        be maintained.
        """

    def AddJPEG(self, scale_factor: float, jpeg_data: Buffer, jpeg_data_size: int, /) -> bool:
        """
        Create a JPEG image representation for |scale_factor|. |jpeg_data| is the
        image data of size |jpeg_data_size|. The JPEG format does not support
        transparency so the alpha byte will be set to 0xFF for all pixels.
        """

    def GetWidth(self, /) -> int:
        """
        Returns the image width in density independent pixel (DIP) units.
        """

    def GetHeight(self, /) -> int:
        """
        Returns the image height in density independent pixel (DIP) units.
        """

    def HasRepresentation(self, scale_factor: float, /) -> bool:
        """
        Returns true if this image contains a representation for |scale_factor|.
        """

    def RemoveRepresentation(self, scale_factor: float, /) -> bool:
        """
        Removes the representation for |scale_factor|. Returns true on success.
        """

    def GetRepresentationInfo(
        self,
        scale_factor: float,
        actual_scale_factor: ctypes.c_float,
        pixel_width: ctypes.c_int,
        pixel_height: ctypes.c_int,
        /,
    ) -> bool:
        """
        Returns information for the representation that most closely matches
        |scale_factor|. |actual_scale_factor| is the actual scale factor for the
        representation. |pixel_width| and |pixel_height| are the representation
        size in pixel coordinates. Returns true on success.
        """

    def GetAsBitmap(
        self,
        scale_factor: float,
        color_type: cef_color_type_t,
        alpha_type: cef_alpha_type_t,
        pixel_width: ctypes.c_int,
        pixel_height: ctypes.c_int,
        /,
    ) -> CefBinaryValue | None:
        """
        Returns the bitmap representation that most closely matches
        |scale_factor|. Only 32-bit RGBA/BGRA formats are supported. |color_type|
        and |alpha_type| values specify the desired output pixel format.
        |pixel_width| and |pixel_height| are the output representation size in
        pixel coordinates. Returns a CefBinaryValue containing the pixel data on
        success or NULL on failure.
        """

    def GetAsPNG(
        self,
        scale_factor: float,
        with_transparency: bool,
        pixel_width: ctypes.c_int,
        pixel_height: ctypes.c_int,
        /,
    ) -> CefBinaryValue | None:
        """
        Returns the PNG representation that most closely matches |scale_factor|.
        If |with_transparency| is true any alpha transparency in the image will be
        represented in the resulting PNG data. |pixel_width| and |pixel_height|
        are the output representation size in pixel coordinates. Returns a
        CefBinaryValue containing the PNG image data on success or NULL on
        failure.
        """

    def GetAsJPEG(
        self,
        scale_factor: float,
        quality: int,
        pixel_width: ctypes.c_int,
        pixel_height: ctypes.c_int,
        /,
    ) -> CefBinaryValue | None:
        """
        Returns the JPEG representation that most closely matches |scale_factor|.
        |quality| determines the compression level with 0 == lowest and 100 ==
        highest. The JPEG format does not support alpha transparency and the alpha
        channel, if any, will be discarded. |pixel_width| and |pixel_height| are
        the output representation size in pixel coordinates. Returns a
        CefBinaryValue containing the JPEG image data on success or NULL on
        failure.
        """
