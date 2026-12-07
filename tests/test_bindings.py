# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ast
import sys
from functools import reduce
from pathlib import Path

import pytest

import cef


def names(node, prefix=''):
    for child in node.body:
        if isinstance(child, ast.FunctionDef):
            yield prefix + child.name
        elif isinstance(child, ast.ClassDef):
            yield from names(
                child,
                f'{prefix}{child.name}.',
            )


def functions():
    other = '_linux' if sys.platform == 'win32' else '_win'

    for stub in Path(cef.__file__).parent.glob(
        '_cef/**/*.pyi',
    ):
        if not stub.stem.endswith(other):
            yield from names(
                ast.parse(stub.read_text('utf-8')),
            )


@pytest.mark.parametrize(
    'name',
    sorted(set(functions())),
)
def test_bound(name):
    *owners, attr = name.split('.')
    assert hasattr(reduce(getattr, owners, cef), attr)
