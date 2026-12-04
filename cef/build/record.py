# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import csv
import importlib.metadata
from collections.abc import Iterable
from pathlib import Path


class Record:
    """An installed distribution's RECORD, the files pip and uv remove when it's uninstalled."""

    __slots__ = ('path', 'base')

    def __init__(self, path: Path, base: Path) -> None:
        self.path = path
        self.base = base

    @classmethod
    def find(cls, distribution: str) -> 'Record | None':
        """The distribution's RECORD, None when it isn't installed."""
        try:
            installed = importlib.metadata.distribution(distribution)
        except importlib.metadata.PackageNotFoundError:
            return None

        record = next((file for file in installed.files or () if file.name == 'RECORD'), None)

        if record is None:
            return None

        return cls(Path(str(installed.locate_file(record))), Path(str(installed.locate_file(''))))

    def add(self, paths: Iterable[Path]) -> None:
        """Lists paths, without a hash since they weren't in the wheel."""
        self.write(paths, listed=True)

    def remove(self, paths: Iterable[Path]) -> None:
        self.write(paths, listed=False)

    def write(self, paths: Iterable[Path], listed: bool) -> None:
        names = {path.relative_to(self.base).as_posix() for path in paths}

        with self.path.open(newline='') as stream:
            rows = [row for row in csv.reader(stream) if row[0] not in names]

        if listed:
            rows += [[name, '', ''] for name in sorted(names)]

        with self.path.open('w', newline='') as stream:
            csv.writer(stream, lineterminator='\n').writerows(rows)
