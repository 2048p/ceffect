# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Squarified treemaps: rectangles sized by value, kept as close to squares as they can be."""

from typing import NamedTuple


class Rect(NamedTuple):
    x: float
    y: float
    width: float
    height: float


def squarify(values: list[int], area: Rect) -> list[Rect]:
    """A rectangle for each of ``values``, sorted biggest first, together filling ``area``."""
    scale = area.width * area.height / sum(values)
    pending = [value * scale for value in values]
    rects: list[Rect] = []
    row: list[float] = []

    while pending:
        side = min(area.width, area.height)

        # A row grows while its rectangles get closer to squares.
        if not row or worst(row + pending[:1], side) <= worst(row, side):
            row.append(pending.pop(0))
        else:
            placed, area = place(row, area)
            rects += placed
            row = []

    return rects + place(row, area)[0]


def worst(row: list[float], side: float) -> float:
    """The worst aspect ratio of ``row`` laid along ``side``."""
    total = sum(row)
    return max(max(side * side * value / (total * total), total * total / (side * side * value)) for value in row)


def place(row: list[float], area: Rect) -> tuple[list[Rect], Rect]:
    """Lays ``row`` along the short side of ``area``, and returns what's left of it."""
    thickness = sum(row) / min(area.width, area.height)
    rects: list[Rect] = []
    offset = 0.0

    for value in row:
        length = value / thickness

        if area.width >= area.height:
            rects.append(Rect(area.x, area.y + offset, thickness, length))
        else:
            rects.append(Rect(area.x + offset, area.y, length, thickness))

        offset += length

    if area.width >= area.height:
        return rects, Rect(area.x + thickness, area.y, area.width - thickness, area.height)

    return rects, Rect(area.x, area.y + thickness, area.width, area.height - thickness)


def cells(count: int, area: Rect) -> list[Rect]:
    """``count`` cells filling ``area`` row by row, about as wide as they're tall."""
    rows = max(1, min(count, round((count * area.height / area.width) ** 0.5)))
    height = area.height / rows
    result: list[Rect] = []

    for row in range(rows):
        columns = count // rows + (row < count % rows)
        width = area.width / columns
        result += [Rect(area.x + column * width, area.y + row * height, width, height) for column in range(columns)]

    return result
