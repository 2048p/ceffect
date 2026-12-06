# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import csv
from collections.abc import Iterable
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path

__all__ = ('Record',)


class Record:
    """Represents an installed distribution's RECORD.

    It lists the files pip and uv remove when it's uninstalled.

    Attributes
    -----------
    path: :class:`pathlib.Path`
        The RECORD file.
    base: :class:`pathlib.Path`
        The folder its paths are relative to, ``site-packages``.
    """

    __slots__ = ('base', 'path')

    def __init__(self, path: Path, base: Path) -> None:
        self.path = path
        self.base = base

    @classmethod
    def of(cls, name: str) -> Record | None:
        """Returns the RECORD of the distribution ``name``.

        ``None`` when it isn't installed.
        """
        try:
            installed = distribution(name)
        except PackageNotFoundError:
            return None

        base = Path(str(installed.locate_file('')))

        for file in installed.files or []:
            if file.name == 'RECORD':
                return cls(base / file, base)

        return None

    def list_paths(self, paths: Iterable[Path]) -> None:
        """Lists ``paths``, without a hash since they weren't in the wheel."""
        names = self.names_of(paths)
        listed = [[name, '', ''] for name in sorted(names)]
        self.write_rows(self.rows_without(names) + listed)

    def unlist_paths(self, paths: Iterable[Path]) -> None:
        """Takes ``paths`` out of the list."""
        self.write_rows(self.rows_without(self.names_of(paths)))

    def names_of(self, paths: Iterable[Path]) -> set[str]:
        """Returns ``paths`` the way RECORD names them.

        Relative to :attr:`base` and with forward slashes.
        """
        return {path.relative_to(self.base).as_posix() for path in paths}

    def rows_without(self, names: set[str]) -> list[list[str]]:
        """Returns the rows of every path listed, except the ones in ``names``."""
        with self.path.open(newline='') as stream:
            return [row for row in csv.reader(stream) if row[0] not in names]

    def write_rows(self, rows: list[list[str]]) -> None:
        """Replaces the RECORD's rows with ``rows``."""
        with self.path.open('w', newline='') as stream:
            csv.writer(stream, lineterminator='\n').writerows(rows)
