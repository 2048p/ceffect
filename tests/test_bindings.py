# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ast import ClassDef, FunctionDef, parse
from functools import reduce
from pathlib import Path
from sys import platform

import pytest

import cef


def function_names(node, prefix=''):
    for child_node in node.body:
        if isinstance(child_node, FunctionDef):
            yield f'{prefix}{child_node.name}'
            continue

        if not isinstance(child_node, ClassDef):
            continue

        yield from function_names(child_node, f'{prefix}{child_node.name}.')


def stub_function_names():
    for stub_path in Path(cef.__file__).parent.glob('_cef/**/*.pyi'):
        if stub_path.stem.endswith('_linux') and platform != 'linux':
            continue

        if stub_path.stem.endswith('_win') and platform != 'win32':
            continue

        yield from function_names(parse(stub_path.read_text('utf-8')))


@pytest.mark.parametrize('name', sorted(set(stub_function_names())))
def test_bound(name):
    *owner_names, attribute_name = name.split('.')

    assert hasattr(reduce(getattr, owner_names, cef), attribute_name)
