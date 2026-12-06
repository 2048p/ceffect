# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Writes the status page: how much of CEF's API the stubs bind, header by header.

python .github/status/status.py <CEF's include folder> <stubs> <stubs from 7 days ago> <output folder>
"""

import ast
import json
import re
import sys
from pathlib import Path
from string import Template

# CEF marks each method of its API with /*--cef(...)--*/.
METHOD = re.compile(r'/\*--cef\([^)]*\)--\*/[^;{(]*?(\w+)\s*\(')
WIDTH, HEIGHT = 560, 420


def methods(header: Path, stub: Path) -> dict[str, bool]:
    """Each method the header declares, and whether the stub binds it."""
    tree = ast.parse(stub.read_text(encoding='utf-8')) if stub.exists() else ast.Module()
    bound = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    return {name: name in bound for name in METHOD.findall(header.read_text(encoding='utf-8'))}


def read(include: Path, stubs: Path) -> dict[str, dict[str, bool]]:
    headers = {}

    for header in sorted(include.glob('**/cef_*.h')):
        name = header.relative_to(include).with_suffix('')

        # The C API and CEF's internals are in other folders.
        if name.parent.name in ('', 'views') and (found := methods(header, stubs / f'{name}.pyi')):
            headers[name.as_posix()] = found

    return headers


def squarify(values: list[int], x: float, y: float, w: float, h: float) -> list[tuple[float, float, float, float]]:
    """Rectangles with the areas of ``values``, biggest first, filling x, y, w, h as squares as they can be."""
    areas = [value * w * h / sum(values) for value in values]
    rects = []

    while areas:
        side = min(w, h)
        row = [areas.pop(0)]

        while areas and worst(row + areas[:1], side) <= worst(row, side):
            row.append(areas.pop(0))

        thickness, offset = sum(row) / side, 0.0

        for area in row:
            rects.append(
                (x, y + offset, thickness, area / thickness) if w >= h else (x + offset, y, area / thickness, thickness)
            )
            offset += area / thickness

        x, y, w, h = (x + thickness, y, w - thickness, h) if w >= h else (x, y + thickness, w, h - thickness)

    return rects


def worst(row: list[float], side: float) -> float:
    return max(max(side * side * area / sum(row) ** 2, sum(row) ** 2 / (side * side * area)) for area in row)


def treemap(title: str, headers: dict[str, dict[str, bool]]) -> str:
    """A tile per header, a cell per method: green when bound."""
    headers = dict(sorted(headers.items(), key=lambda header: -len(header[1])))
    done = sum(sum(found.values()) for found in headers.values())
    total = sum(len(found) for found in headers.values())
    svg = []

    for (name, found), (x, y, w, h) in zip(
        headers.items(), squarify([len(f) for f in headers.values()], 0, 0, WIDTH, HEIGHT)
    ):
        rows = max(1, round((len(found) * h / w) ** 0.5))
        columns = -(-len(found) // rows)

        for index, bound in enumerate(sorted(found.values(), reverse=True)):
            cell = f'x="{x + index % columns * w / columns:.1f}" y="{y + index // columns * h / rows:.1f}"'
            svg.append(f'<rect {cell} width="{w / columns:.1f}" height="{h / rows:.1f}" class="{"bound" * bound}"/>')

        svg.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" class="tile"><title>{name}</title></rect>'
        )
        svg.append(f'<text x="{x + 4:.1f}" y="{y + 14:.1f}">{name.split("cef_")[-1][: int(w / 7)] if h > 20 else ""}</text>')

    return f'<figure><figcaption>{title}: {100 * done / total:.2f}% ({done}/{total})</figcaption><svg viewBox="0 0 {WIDTH} {HEIGHT}">{"".join(svg)}</svg></figure>'


def badge(label: str, message: str) -> str:
    return json.dumps({'schemaVersion': 1, 'label': label, 'message': message, 'color': 'blue'})


def main(include: Path, stubs: Path, previous: Path, output: Path) -> None:
    headers = read(include, stubs)
    before = read(include, previous)
    done = sum(sum(found.values()) for found in headers.values())
    total = sum(len(found) for found in headers.values())
    added = done - sum(sum(found.values()) for found in before.values())

    browser = {name: found for name, found in headers.items() if not name.startswith('views/')}
    views = {name: found for name, found in headers.items() if name.startswith('views/')}
    page = Template((Path(__file__).parent / 'index.html.in').read_text())

    (output / 'badges').mkdir(parents=True, exist_ok=True)
    (output / 'badges' / 'api.json').write_text(badge('CEF API', f'{100 * done / total:.2f}%'))
    (output / 'badges' / 'added.json').write_text(badge('last 7 days', f'+{added} methods'))
    (output / 'index.html').write_text(page.substitute(maps=treemap('Browser', browser) + treemap('Views', views)))


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:5]))
