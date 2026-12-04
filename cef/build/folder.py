# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import shutil
from collections.abc import Iterable, Iterator
from pathlib import Path


class Folder:
    """A folder files are installed in, by name: a file or a folder of them."""

    __slots__ = ('path',)

    def __init__(self, path: Path) -> None:
        self.path = path

    def has(self, name: str) -> bool:
        return (self.path / name).is_file()

    def files(self, names: Iterable[str]) -> Iterator[Path]:
        """The files named, and the ones in the folders named."""
        for name in names:
            path = self.path / name

            if path.is_dir():
                yield from (child for child in path.rglob('*') if child.is_file())
            elif path.is_file():
                yield path

    def take(self, other: Path) -> None:
        """Moves other's files and folders in, replacing the ones with their names."""
        for path in other.iterdir():
            self.remove((path.name,))
            path.replace(self.path / path.name)

    def remove(self, names: Iterable[str]) -> None:
        for name in names:
            path = self.path / name

            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
