# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# /// script
# dependencies = ['pandas', 'plotly']
# ///

"""Writes the status page, a treemap of CEF's API where each method ceffect's stubs bind is green.

uv run .github/status/status.py <CEF's include folder> <stubs> <stubs from 7 days ago> <output folder>
"""

import ast
import json
import re
import sys
from pathlib import Path

import pandas
import plotly.express as px

# CEF marks each method of its API with /*--cef(...)--*/.
METHOD = re.compile(r'/\*--cef\([^)]*\)--\*/[^;{(]*?(\w+)\s*\(')
COLORS = {'bound': '#2ea043', 'missing': '#6e7681', '(?)': '#30363d'}


def bound(stub: Path) -> set[str]:
    """The functions ``stub`` binds."""
    tree = ast.parse(stub.read_text(encoding='utf-8')) if stub.exists() else ast.Module()
    return {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


def read_header(header: Path, include: Path, stubs: Path) -> list[dict[str, str]]:
    """A row per method ``header`` declares, bound when its stub has it."""
    names = bound(stubs / header.relative_to(include).with_suffix('.pyi'))
    area = 'Views' if header.parent.name == 'views' else 'Browser'
    return [
        {'area': area, 'header': header.stem, 'method': method, 'state': 'bound' if method in names else 'missing'}
        for method in METHOD.findall(header.read_text(encoding='utf-8'))
    ]


def methods(include: Path, stubs: Path) -> pandas.DataFrame:
    """Every method of the browser and views headers."""
    headers = [*include.glob('cef_*.h'), *include.glob('views/cef_*.h')]
    return pandas.DataFrame([row for header in headers for row in read_header(header, include, stubs)])


def coverage(rows: pandas.DataFrame) -> str:
    return f'{100 * (rows.state == "bound").mean():.2f}%'


def added(now: pandas.DataFrame, before: pandas.DataFrame) -> str:
    return f'+{(now.state == "bound").sum() - (before.state == "bound").sum()} methods'


def treemap(rows: pandas.DataFrame, path: Path) -> None:
    """A tile per header and a cell per method, like AnyPS5's status page."""
    figure = px.treemap(rows, path=['area', 'header', 'method'], color='state', color_discrete_map=COLORS)
    figure.update_layout(title=f'CEF API: {coverage(rows)}', template='plotly_dark')
    figure.write_html(path, include_plotlyjs='cdn')


def badge(path: Path, label: str, message: str) -> None:
    """A shields.io endpoint badge."""
    path.write_text(json.dumps({'schemaVersion': 1, 'label': label, 'message': message, 'color': 'blue'}))


def main(include: Path, stubs: Path, previous: Path, output: Path) -> None:
    now = methods(include, stubs)
    (output / 'badges').mkdir(parents=True, exist_ok=True)
    treemap(now, output / 'index.html')
    badge(output / 'badges' / 'api.json', 'CEF API', coverage(now))
    badge(output / 'badges' / 'added.json', 'last 7 days', added(now, methods(include, previous)))


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:5]))
