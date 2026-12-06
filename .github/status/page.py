# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""The status page: a treemap per group of headers, a tile per header and a cell per method."""

from html import escape
from pathlib import Path
from string import Template

from api import Header, totals
from treemap import Rect, cells, squarify

TEMPLATE = Template((Path(__file__).parent / 'index.html.in').read_text(encoding='utf-8'))
WIDTH, HEIGHT = 560, 420
BOUND, NOT_BOUND, BORDER = '#2ea043', '#6e7681', '#0d1117'


def render(headers: list[Header]) -> str:
    """The whole page."""
    browser = [header for header in headers if not header.name.startswith('views/')]
    views = [header for header in headers if header.name.startswith('views/')]

    return TEMPLATE.substitute(
        summary=f'CEF API: {summary(headers)}',
        maps=treemap('Browser', browser) + treemap('Views', views),
    )


def summary(headers: list[Header]) -> str:
    done, total = totals(headers)
    return f'{100 * done / total:.2f}% ({done}/{total} methods)'


def treemap(title: str, headers: list[Header]) -> str:
    """A group's heading and its map."""
    headers = sorted(headers, key=lambda header: header.total, reverse=True)
    tiles = squarify([header.total for header in headers], Rect(0, 0, WIDTH, HEIGHT))
    body = ''.join(tile(header, rect) for header, rect in zip(headers, tiles))

    return (
        f'<figure><figcaption>{title}: {summary(headers)}</figcaption>'
        f'<svg viewBox="0 0 {WIDTH} {HEIGHT}">{body}</svg></figure>'
    )


def tile(header: Header, area: Rect) -> str:
    """A header's tile, its bound methods first."""
    methods = sorted(header.methods.items(), key=lambda method: not method[1])
    inside = Rect(area.x + 1, area.y + 1, area.width - 2, area.height - 2)
    body = ''.join(
        rect(cell, BOUND if bound else NOT_BOUND, f'<title>{escape(name)}</title>')
        for (name, bound), cell in zip(methods, cells(header.total, inside))
    )

    return (
        f'<g><title>{escape(header.name)}: {header.done}/{header.total}</title>{body}'
        f'{rect(area, "none", stroke=2)}{label(header, area)}</g>'
    )


def label(header: Header, area: Rect) -> str:
    """The header's short name, when the tile has room for it."""
    name = header.name.removeprefix('views/').removeprefix('cef_').removesuffix('.h')

    if area.height < 20 or len(name) * 7 > area.width - 8:
        return ''

    return f'<text x="{area.x + 5:.1f}" y="{area.y + 15:.1f}">{escape(name)}</text>'


def rect(area: Rect, fill: str, content: str = '', stroke: float = 0.5) -> str:
    return (
        f'<rect x="{area.x:.1f}" y="{area.y:.1f}" width="{area.width:.1f}" height="{area.height:.1f}" '
        f'fill="{fill}" stroke="{BORDER}" stroke-width="{stroke}">{content}</rect>'
    )
