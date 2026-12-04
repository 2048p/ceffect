# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import csv
from collections.abc import Iterable
from importlib.metadata import Distribution, PackageNotFoundError, distribution
from pathlib import Path

Row = list[str]


class Record:
    """An installed distribution's RECORD, the files pip and uv remove when it's uninstalled."""

    __slots__ = ('path', 'base')

    def __init__(self, path: Path, base: Path) -> None:
        self.path = path
        self.base = base

    @classmethod
    def of(cls, name: str) -> 'Record | None':
        """The RECORD of the distribution named, None when it isn't installed."""
        installed = cls.installed_distribution(name)
        return cls.of_distribution(installed) if installed else None

    @staticmethod
    def installed_distribution(name: str) -> Distribution | None:
        try:
            return distribution(name)
        except PackageNotFoundError:
            return None

    @classmethod
    def of_distribution(cls, installed: Distribution) -> 'Record | None':
        record = next((file for file in installed.files or () if file.name == 'RECORD'), None)
        return cls(Path(str(installed.locate_file(record))), Path(str(installed.locate_file('')))) if record else None

    def list_paths(self, paths: Iterable[Path]) -> None:
        """Lists paths, without a hash since they weren't in the wheel."""
        names = self.names_of(paths)
        self.write_rows(self.rows_without(names) + self.rows_for(names))

    def unlist_paths(self, paths: Iterable[Path]) -> None:
        self.write_rows(self.rows_without(self.names_of(paths)))

    def names_of(self, paths: Iterable[Path]) -> set[str]:
        """paths as RECORD names them, relative to site-packages."""
        return {path.relative_to(self.base).as_posix() for path in paths}

    def rows_without(self, names: set[str]) -> list[Row]:
        with self.path.open(newline='') as stream:
            return [row for row in csv.reader(stream) if row[0] not in names]

    def write(self, paths: Iterable[Path], listed: bool) -> None:
        names = {path.relative_to(self.base).as_posix() for path in paths}

        with self.path.open(newline='') as stream:
            rows = [row for row in csv.reader(stream) if row[0] not in names]

        if listed:
            rows += [[name, '', ''] for name in sorted(names)]

        with self.path.open('w', newline='') as stream:
            csv.writer(stream, lineterminator='\n').writerows(rows)
