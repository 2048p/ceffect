# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# /// script
# dependencies = ['pandas', 'plotly']
# ///

"""Writes the status page, a treemap of CEF's API.

Each method the stubs bind is green, each missing one gray.

uv run .github/status/status.py <include> <stubs> <old stubs> <output>
"""

from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

import plotly.express as px
from pandas import DataFrame, concat


class Header:
    """Represents a header of CEF's API and its stub in ceffect.

    Attributes
    -----------
    path: :class:`Path`
        The header, in CEF's include folder.
    stub: :class:`Path`
        Its stub, in ceffect's cef/_cef folder.
    """

    __slots__ = ('path', 'stub')

    def __init__(self, name: Path, include: Path, stubs: Path) -> None:
        self.path = include / name
        self.stub = stubs / name.with_suffix('.pyi')

    @property
    def area(self) -> str:
        """:class:`str`: ``Views`` for the views headers, else ``Browser``."""
        return 'Views' if self.path.parent.name == 'views' else 'Browser'

    @property
    def methods(self) -> list[str]:
        """List[:class:`str`]: The methods CEF marks with ``/*--cef()--*/``."""
        return re.findall(
            r'/\*--cef\([^)]*\)--\*/[^;{(]*?(\w+)\s*\(',
            self.path.read_text('utf-8'),
        )

    @property
    def bound(self) -> set[str]:
        """Set[:class:`str`]: The functions the stub declares, if it exists."""
        if not self.stub.exists():
            return set()

        return {
            node.name
            for node in ast.walk(ast.parse(self.stub.read_text('utf-8')))
            if isinstance(node, ast.FunctionDef)
        }

    def rows(self) -> DataFrame:
        """Returns a row per method: its area, header, name and if it's bound."""
        methods, bound = self.methods, self.bound

        return DataFrame(
            {
                'area': self.area,
                'header': self.path.stem,
                'method': methods,
                'bound': [method in bound for method in methods],
            }
        )


class Status:
    """Represents how much of CEF's browser and views API the stubs bind.

    Attributes
    -----------
    rows: :class:`DataFrame`
        A row per method of the API, as :meth:`Header.rows` returns them.
    """

    __slots__ = ('rows',)

    def __init__(self, include: Path, stubs: Path) -> None:
        self.rows = concat(
            Header(path.relative_to(include), include, stubs).rows()
            for path in [
                *include.glob('cef_*.h'),
                *include.glob('views/cef_*.h'),
            ]
        )

    @property
    def coverage(self) -> str:
        """:class:`str`: The percentage of methods bound, like ``73.27%``."""
        return f'{100 * self.rows.bound.mean():.2f}%'

    def added_since(self, before: Status) -> str:
        """Returns how many more methods are bound, like ``+12 methods``."""
        return f'+{self.rows.bound.sum() - before.rows.bound.sum()} methods'

    def write_treemap(self, path: Path) -> None:
        """Writes the treemap to ``path``.

        A tile per header and a cell per method, green when it's bound.
        """
        figure = px.treemap(
            self.rows,
            path=['area', 'header', 'method'],
            color=self.rows.bound.map({True: 'bound', False: 'missing'}),
            color_discrete_map={
                'bound': '#2ea043',
                'missing': '#6e7681',
                '(?)': '#30363d',
            },
        )
        figure.update_layout(
            title=f'CEF API: {self.coverage}',
            template='plotly_dark',
        )
        figure.write_html(path, include_plotlyjs='cdn')


def write_badge(path: Path, label: str, message: str) -> None:
    """Writes a shields.io endpoint badge to ``path``.

    ``label`` shows on its left and ``message`` on its right.
    """
    with path.open('w') as file:
        json.dump(
            {
                'schemaVersion': 1,
                'label': label,
                'message': message,
                'color': 'blue',
            },
            file,
        )


def main(include: Path, stubs: Path, old: Path, output: Path) -> None:
    """Writes index.html, badges/api.json and badges/added.json into ``output``.

    ``old`` holds the stubs of 7 days ago, badges/added.json counts from them.
    """
    now, before = Status(include, stubs), Status(include, old)
    (output / 'badges').mkdir(parents=True, exist_ok=True)

    now.write_treemap(output / 'index.html')
    write_badge(output / 'badges/api.json', 'CEF API', now.coverage)
    write_badge(output / 'badges/added.json', 'last 7 days', now.added_since(before))


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:5]))
