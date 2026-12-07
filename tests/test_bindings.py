# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ast
import sys
from functools import reduce
from pathlib import Path

import pytest

import cef


def names(node, prefix=''):
    for child_node in node.body:
        if isinstance(child_node, ast.FunctionDef):
            yield prefix + child_node.name
            continue

        if not isinstance(child_node, ast.ClassDef):
            continue

        yield from names(
            child_node,
            f'{prefix}{child_node.name}.',
        )


def functions():
    for stub_path in Path(cef.__file__).parent.glob(
        '_cef/**/*.pyi',
    ):
        if not stub_path.stem.endswith('_linux' if sys.platform == 'win32' else '_win'):
            yield from names(
                ast.parse(stub_path.read_text('utf-8')),
            )


@pytest.mark.parametrize(
    'name',
    sorted(set(functions())),
)
def test_bound(name):
    *owner_names, attribute_name = name.split('.')

    assert hasattr(reduce(getattr, owner_names, cef), attribute_name)
