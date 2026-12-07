# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import shutil
from collections.abc import Iterable
from pathlib import Path

from . import _cef_binary

__all__ = (
    'Folder',
    'PackageFolder',
)


class Folder:
    __slots__ = ('path',)

    def __init__(self, path: Path) -> None:
        self.path = path

    def path_of(self, name: str) -> Path:
        return self.path / name

    def files_named(self, names: Iterable[str]) -> list[Path]:
        return [file_path for file_name in names for file_path in self.files_of(file_name)]

    def files_of(self, name: str) -> list[Path]:
        found_path = self.path_of(name)

        if found_path.is_dir():
            return [file_path for file_path in found_path.rglob('*') if file_path.is_file()]

        if not found_path.is_file():
            return []

        return [found_path]

    def move_in(self, other: Folder) -> None:
        for moved_path in other.path.iterdir():
            self.delete(moved_path.name)
            moved_path.replace(self.path_of(moved_path.name))

    def delete(self, name: str) -> None:
        deleted_path = self.path_of(name)

        if not deleted_path.is_dir():
            deleted_path.unlink(missing_ok=True)
            return

        shutil.rmtree(deleted_path)


class PackageFolder(Folder):
    __slots__ = ()

    def __init__(self) -> None:
        super().__init__(Path(_cef_binary.__file__).absolute().parent.parent)
