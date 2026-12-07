# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# /// script
# requires-python = '>=3.10'
# ///

"""Checks the code shapes ruff doesn't: one guard per failure case, early
returns instead of returning in one go, ``if not x`` and no comments in cef/.

uv run .github/style/style.py
"""

from __future__ import annotations

import ast
import io
import re
import subprocess
import sys
import tokenize
from collections.abc import Callable, Iterator
from pathlib import Path

EXITS = (ast.Return, ast.Raise, ast.Continue, ast.Break)


def joined_guard(node: ast.AST) -> bool:
    if not isinstance(node, ast.If):
        return False

    if not isinstance(node.test, ast.BoolOp):
        return False

    if not isinstance(node.test.op, ast.Or):
        return False

    return isinstance(node.body[-1], EXITS)


def return_in_one_go(node: ast.AST) -> bool:
    if not isinstance(node, ast.Return):
        return False

    return isinstance(node.value, (ast.IfExp, ast.BoolOp))


def both_branches_return(node: ast.AST) -> bool:
    if not isinstance(node, ast.If):
        return False

    if not node.orelse:
        return False

    if not isinstance(node.body[-1], ast.Return):
        return False

    return isinstance(node.orelse[-1], ast.Return)


def none_comparison(node: ast.AST) -> bool:
    if not isinstance(node, ast.Compare):
        return False

    if not isinstance(node.ops[0], (ast.Is, ast.IsNot)):
        return False

    return ast.unparse(node.comparators[0]) == 'None'


PYTHON_CHECKS: dict[Callable[[ast.AST], bool], str] = {
    joined_guard: 'one guard per failure case, not joined with or',
    return_in_one_go: 'return early, not with a conditional or and/or',
    both_branches_return: 'return early, not from both branches of an if/else',
    none_comparison: 'if not x, not is None',
}

CPP_JOINED_GUARD = re.compile(r'^\s*if \(.*\|\|.*\)\n\s*(return|continue|break|throw)\b', re.MULTILINE)

CPP_CONDITIONAL_RETURN = re.compile(r'^\s*return [^;]* \? [^;]* : ', re.MULTILINE)

CPP_CHECKS = {
    CPP_JOINED_GUARD: 'one guard per failure case, not joined with ||',
    CPP_CONDITIONAL_RETURN: 'return early, not with ?:',
}


def python_problems(path: Path, source: str) -> Iterator[tuple[int, str]]:
    for node in ast.walk(ast.parse(source)):
        for check, message in PYTHON_CHECKS.items():
            if not check(node):
                continue

            yield node.lineno, message


def comment_problems(path: Path, source: str) -> Iterator[tuple[int, str]]:
    if path.parts[0] != 'cef':
        return

    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type != tokenize.COMMENT:
            continue

        if token.start[0] <= 2:
            continue

        yield token.start[0], 'no comments in cef/, the code reads without them'


def cpp_problems(path: Path, source: str) -> Iterator[tuple[int, str]]:
    for pattern, message in CPP_CHECKS.items():
        for match in pattern.finditer(source):
            yield source.count('\n', 0, match.start()) + 1, message


def problems() -> Iterator[str]:
    tracked_files = subprocess.run(
        ['git', 'ls-files', '*.py', 'src/*.cc', 'src/*.h'],
        capture_output=True,
        check=True,
        text=True,
    ).stdout.split()

    for file_name in tracked_files:
        path = Path(file_name)
        source = path.read_text('utf-8')
        checks = (python_problems, comment_problems) if path.suffix == '.py' else (cpp_problems,)

        for check in checks:
            for line, message in check(path, source):
                yield f'{path}:{line}: {message}'


def main() -> None:
    found_problems = list(problems())

    if not found_problems:
        return

    print('\n'.join(found_problems))
    sys.exit(1)


if __name__ == '__main__':
    main()
