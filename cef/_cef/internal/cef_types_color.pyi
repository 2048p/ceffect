# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import enum
from typing import Final

class cef_color_type_t(enum.IntEnum):
    """
    Describes how to interpret the components of a pixel.
    """

    CEF_COLOR_TYPE_RGBA_8888 = 0
    """
    RGBA with 8 bits per pixel (32bits total).
    """

    CEF_COLOR_TYPE_BGRA_8888 = 1
    """
    BGRA with 8 bits per pixel (32bits total).
    """

    CEF_COLOR_TYPE_NUM_VALUES = 2

CEF_COLOR_TYPE_RGBA_8888: Final = cef_color_type_t.CEF_COLOR_TYPE_RGBA_8888
CEF_COLOR_TYPE_BGRA_8888: Final = cef_color_type_t.CEF_COLOR_TYPE_BGRA_8888
CEF_COLOR_TYPE_NUM_VALUES: Final = cef_color_type_t.CEF_COLOR_TYPE_NUM_VALUES
