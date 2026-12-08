# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import overload

class CefPoint:
    """
    Class representing a point.
    """

    x: int
    y: int

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, x: int, y: int, /) -> None: ...
    def IsEmpty(self, /) -> bool: ...
    def Set(self, x_val: int, y_val: int, /) -> None: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __ne__(self, other: object, /) -> bool: ...

class CefRect:
    """
    Class representing a rectangle.
    """

    x: int
    y: int
    width: int
    height: int

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, x: int, y: int, width: int, height: int, /) -> None: ...
    def IsEmpty(self, /) -> bool: ...
    def Set(self, x_val: int, y_val: int, width_val: int, height_val: int, /) -> None: ...
    @overload
    def Contains(self, point_x: int, point_y: int, /) -> bool:
        """
        Returns true if the point identified by point_x and point_y falls inside
        this rectangle.  The point (x, y) is inside the rectangle, but the
        point (x + width, y + height) is not.
        """
    @overload
    def Contains(self, point: CefPoint, /) -> bool: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __ne__(self, other: object, /) -> bool: ...

class CefSize:
    """
    Class representing a size.
    """

    width: int
    height: int

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, width: int, height: int, /) -> None: ...
    def IsEmpty(self, /) -> bool: ...
    def Set(self, width_val: int, height_val: int, /) -> None: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __ne__(self, other: object, /) -> bool: ...

class CefRange:
    """
    Class representing a range.
    """

    from_: int
    to: int

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, from_: int, to: int, /) -> None: ...
    @staticmethod
    def InvalidRange() -> CefRange: ...
    def Set(self, from_val: int, to_val: int, /) -> None: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __ne__(self, other: object, /) -> bool: ...

class CefInsets:
    """
    Class representing insets.
    """

    top: int
    left: int
    bottom: int
    right: int

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, top: int, left: int, bottom: int, right: int, /) -> None: ...
    def Set(self, top_val: int, left_val: int, bottom_val: int, right_val: int, /) -> None: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __ne__(self, other: object, /) -> bool: ...

class CefDraggableRegion:
    """
    Class representing a draggable region.
    """

    bounds: CefRect
    """
    Bounds of the region.
    """

    draggable: int
    """
    True (1) this this region is draggable and false (0) otherwise.
    """

    @overload
    def __init__(self, /) -> None: ...
    @overload
    def __init__(self, bounds: CefRect, draggable: bool, /) -> None: ...
    def Set(self, bounds_val: CefRect, draggable_val: bool, /) -> None: ...
    def __eq__(self, other: object, /) -> bool: ...
    def __ne__(self, other: object, /) -> bool: ...
