# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Writes the status page: how much of CEF's API ceffect binds.

python .github/status/status.py <cef include folder> <stubs folder> <stubs folder from 7 days ago> <output folder>
"""

import ast
import json
import re
import sys
from pathlib import Path

# CEF marks every method of its API with /*--cef(...)--*/, its own translator reads them too.
ANNOTATION = re.compile(r'^\s*/\*--cef\(')
CLASS = re.compile(r'^class\s+(?:CEF_EXPORT\s+)?(\w+)\b[^;]*$')
NAME = re.compile(r'(\w+)\s*\(')
SKIPPED = ('base', 'capi', 'internal', 'test')


def api_of(header: Path) -> list[str]:
    """The methods ``header`` declares, as ``Class.Method`` or ``Function``."""
    names: list[str] = []
    lines = header.read_text(encoding='utf-8').splitlines()
    current = None

    for index, line in enumerate(lines):
        if match := CLASS.match(line):
            current = match.group(1)
        elif line.startswith('};'):
            current = None
        elif ANNOTATION.match(line):
            declaration = ''

            for following in lines[index + 1 : index + 8]:
                # A class's own annotation, not a method's.
                if following.strip().startswith(('class ', '//')):
                    break

                declaration += following.strip()

                if match := NAME.search(declaration):
                    names.append(f'{current}.{match.group(1)}' if current else match.group(1))
                    break

    return names


def bound_in(stub: Path) -> set[str]:
    """The classes, methods and functions ``stub`` declares."""
    names: set[str] = set()

    if not stub.is_file():
        return names

    for node in ast.parse(stub.read_text(encoding='utf-8')).body:
        if isinstance(node, ast.ClassDef):
            names.update(f'{node.name}.{method.name}' for method in node.body if isinstance(method, ast.FunctionDef))
        elif isinstance(node, ast.FunctionDef):
            names.add(node.name)

    return names


def badge(label: str, message: str, color: str) -> dict[str, object]:
    """A shields.io endpoint badge."""
    return {'schemaVersion': 1, 'label': label, 'message': message, 'color': color}


def main(include: Path, stubs: Path, previous: Path, output: Path) -> None:
    headers: dict[str, dict[str, bool]] = {}
    added = 0

    for header in sorted(include.rglob('*.h')):
        relative = header.relative_to(include)

        if relative.parts[0] in SKIPPED or not (names := api_of(header)):
            continue

        bound = bound_in(stubs / relative.with_suffix('.pyi'))
        before = bound_in(previous / relative.with_suffix('.pyi'))
        headers[relative.as_posix()] = {name: name in bound for name in names}
        added += sum(name in bound and name not in before for name in names)

    total = sum(len(methods) for methods in headers.values())
    done = sum(sum(methods.values()) for methods in headers.values())
    percent = 100 * done / total
    started = sum(any(methods.values()) for methods in headers.values())
    color = next(
        color for limit, color in ((90, 'brightgreen'), (60, 'green'), (30, 'yellow'), (0, 'orange')) if percent >= limit
    )

    status = {'done': done, 'total': total, 'added': added, 'headers': headers}
    badges = {
        'api': badge('CEF API', f'{percent:.2f}%', color),
        'headers': badge('headers', f'{started}/{len(headers)}', 'blue'),
        'added': badge('last 7 days', f'+{added} methods', 'blue'),
    }

    (output / 'badges').mkdir(parents=True, exist_ok=True)
    (output / 'status.json').write_text(json.dumps(status), encoding='utf-8')

    for name, content in badges.items():
        (output / 'badges' / f'{name}.json').write_text(json.dumps(content), encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:5]))
