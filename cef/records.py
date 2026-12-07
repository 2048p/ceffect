# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import csv
from collections.abc import Iterable
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path

__all__ = ('PackageRecord',)


class PackageRecord:
    __slots__ = ('path', 'site_packages_path')

    def __init__(self, path: Path, site_packages_path: Path) -> None:
        self.path = path
        self.site_packages_path = site_packages_path

    @classmethod
    def of_package(cls, package_name: str) -> PackageRecord | None:
        try:
            package = distribution(package_name)
        except PackageNotFoundError:
            return None

        if not package.files:
            return None

        site_packages_path = Path(str(package.locate_file('')))

        for package_file in package.files:
            if package_file.name != 'RECORD':
                continue

            return cls(site_packages_path / package_file, site_packages_path)

        return None

    def add_paths(self, paths: Iterable[Path]) -> None:
        added_names = self.names_of(paths)
        added_rows = [[added_name, '', ''] for added_name in sorted(added_names)]

        self.write_rows(self.rows_without(added_names) + added_rows)

    def remove_paths(self, paths: Iterable[Path]) -> None:
        self.write_rows(self.rows_without(self.names_of(paths)))

    def names_of(self, paths: Iterable[Path]) -> set[str]:
        return {path.relative_to(self.site_packages_path).as_posix() for path in paths}

    def rows_without(self, names: set[str]) -> list[list[str]]:
        with self.path.open(newline='') as record_file:
            return [record_row for record_row in csv.reader(record_file) if record_row[0] not in names]

    def write_rows(self, rows: list[list[str]]) -> None:
        with self.path.open('w', newline='') as record_file:
            csv.writer(record_file, lineterminator='\n').writerows(rows)
