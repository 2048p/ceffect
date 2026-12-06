# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Checks that every function the stubs declare is bound.

One test per function, its id is the name, like
``CefBrowserHost.GetZoomLevel``. pytest -v logs each one.
"""

import ast
import sys
from collections.abc import Iterator
from functools import reduce
from pathlib import Path

import pytest

import cef


def functions(node: ast.ClassDef | ast.Module, prefix: str = '') -> Iterator[str]:
    """Yields the qualified functions under ``node``, like ``CefBrowser.GetHost``."""
    for child in node.body:
        if isinstance(child, ast.ClassDef):
            yield from functions(child, f'{prefix}{child.name}.')
        elif isinstance(child, ast.FunctionDef):
            yield prefix + child.name


def trees() -> Iterator[ast.Module]:
    """Yields each stub of cef parsed, except the other platform's, like cef_win.pyi."""
    other = '_linux' if sys.platform == 'win32' else '_win'

    for stub in (Path(cef.__file__).parent / '_cef').rglob('*.pyi'):
        if not stub.stem.endswith(other):
            yield ast.parse(stub.read_text('utf-8'))


@pytest.mark.parametrize(
    'name',
    sorted({name for tree in trees() for name in functions(tree)}),
)
def test_bound(name: str) -> None:
    """Raises AttributeError when cef doesn't have ``name``."""
    reduce(getattr, name.split('.'), cef)
