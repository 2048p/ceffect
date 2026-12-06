# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""CEF's API as its headers declare it, and how much of it the stubs bind."""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path

# CEF marks each method of its API with /*--cef(...)--*/, its own translator reads them too.
ANNOTATION = re.compile(r'\s*/\*--cef\(')
CLASS = re.compile(r'class\s+(?:CEF_EXPORT\s+)?(\w+)\b[^;]*$')
NAME = re.compile(r'(\w+)\s*\(')

# Header folders that aren't API: helpers, the C API and CEF's internals.
SKIPPED = ('base', 'capi', 'internal', 'test')


@dataclass(frozen=True)
class Header:
    """A header of CEF's API, with whether each of its methods is bound."""

    name: str
    methods: dict[str, bool]

    @property
    def done(self) -> int:
        return sum(self.methods.values())

    @property
    def total(self) -> int:
        return len(self.methods)


def totals(headers: list[Header]) -> tuple[int, int]:
    """The methods bound and the methods declared, across ``headers``."""
    return sum(header.done for header in headers), sum(header.total for header in headers)


def read(include: Path, stubs: Path) -> list[Header]:
    """Every header in ``include`` that declares API, checked against the stubs in ``stubs``."""
    headers: list[Header] = []

    for path in sorted(include.rglob('*.h')):
        relative = path.relative_to(include)

        if relative.parts[0] in SKIPPED or not (declared := declared_in(path)):
            continue

        bound = bound_in(stubs / relative.with_suffix('.pyi'))
        headers.append(Header(relative.as_posix(), {name: name in bound for name in declared}))

    return headers


def declared_in(path: Path) -> list[str]:
    """The methods a header declares, as ``Class.Method`` or ``Function``."""
    lines = path.read_text(encoding='utf-8').splitlines()
    names: list[str] = []
    current = None

    for index, line in enumerate(lines):
        if match := CLASS.match(line):
            current = match.group(1)
        elif line.startswith('};'):
            current = None
        elif ANNOTATION.match(line) and (name := method_after(lines[index + 1 : index + 8])):
            names.append(f'{current}.{name}' if current else name)

    return names


def method_after(lines: list[str]) -> str | None:
    """The method an annotation is on, ``None`` when it's on a class."""
    declaration = ''

    for line in lines:
        if line.strip().startswith(('class ', '//')):
            return None

        declaration += line.strip()

        if match := NAME.search(declaration):
            return match.group(1)

    return None


def bound_in(path: Path) -> set[str]:
    """The methods and functions a stub declares."""
    if not path.is_file():
        return set()

    names: set[str] = set()

    for node in ast.parse(path.read_text(encoding='utf-8')).body:
        if isinstance(node, ast.ClassDef):
            names.update(f'{node.name}.{method.name}' for method in node.body if isinstance(method, ast.FunctionDef))
        elif isinstance(node, ast.FunctionDef):
            names.add(node.name)

    return names
