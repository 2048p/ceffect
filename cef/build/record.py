# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import csv
from collections.abc import Iterable
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path

__all__ = ('Record',)


class Record:
    __slots__ = ('base', 'path')

    def __init__(self, path: Path, base: Path) -> None:
        self.path = path
        self.base = base

    @classmethod
    def of(cls, name: str) -> Record | None:
        try:
            package = distribution(name)
        except PackageNotFoundError:
            return None

        site_packages = Path(str(package.locate_file('')))

        for package_file in package.files or []:
            if package_file.name != 'RECORD':
                continue

            return cls(site_packages / package_file, site_packages)

        return None

    def list_paths(self, paths: Iterable[Path]) -> None:
        record_names = self.names_of(paths)

        self.write_rows(
            self.rows_without(record_names)
            + [[record_name, '', ''] for record_name in sorted(record_names)],
        )

    def unlist_paths(self, paths: Iterable[Path]) -> None:
        self.write_rows(self.rows_without(self.names_of(paths)))

    def names_of(self, paths: Iterable[Path]) -> set[str]:
        return {file_path.relative_to(self.base).as_posix() for file_path in paths}

    def rows_without(self, names: set[str]) -> list[list[str]]:
        with self.path.open(newline='') as record_file:
            return [
                record_row for record_row in csv.reader(record_file) if record_row[0] not in names
            ]

    def write_rows(self, rows: list[list[str]]) -> None:
        with self.path.open('w', newline='') as record_file:
            csv.writer(record_file, lineterminator='\n').writerows(rows)
