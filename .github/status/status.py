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
    tree = ast.parse(stub.read_text(encoding='utf-8')) if stub.exists() else ast.Module()
    return {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


def methods(include: Path, stubs: Path) -> pandas.DataFrame:
    rows = []

    for header in [*include.glob('cef_*.h'), *include.glob('views/cef_*.h')]:
        names = bound(stubs / header.relative_to(include).with_suffix('.pyi'))
        area = 'Views' if header.parent.name == 'views' else 'Browser'

        rows += [
            {'area': area, 'header': header.stem, 'method': method, 'state': 'bound' if method in names else 'missing'}
            for method in METHOD.findall(header.read_text(encoding='utf-8'))
        ]

    return pandas.DataFrame(rows)


def badge(path: Path, label: str, message: str) -> None:
    path.write_text(json.dumps({'schemaVersion': 1, 'label': label, 'message': message, 'color': 'blue'}))


def main(include: Path, stubs: Path, previous: Path, output: Path) -> None:
    now, before = methods(include, stubs), methods(include, previous)
    done = (now.state == 'bound').sum()
    added = done - (before.state == 'bound').sum()
    title = f'CEF API: {100 * done / len(now):.2f}% ({done}/{len(now)})'

    figure = px.treemap(now, path=['area', 'header', 'method'], color='state', color_discrete_map=COLORS, title=title)
    (output / 'badges').mkdir(parents=True, exist_ok=True)
    figure.update_layout(template='plotly_dark').write_html(output / 'index.html', include_plotlyjs='cdn')
    badge(output / 'badges' / 'api.json', 'CEF API', f'{100 * done / len(now):.2f}%')
    badge(output / 'badges' / 'added.json', 'last 7 days', f'+{added} methods')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:5]))
