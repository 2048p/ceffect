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

    def file_paths_named(self, names: Iterable[str]) -> list[Path]:
        file_paths: list[Path] = []

        for name in names:
            file_paths += self.file_paths_of(name)

        return file_paths

    def file_paths_of(self, name: str) -> list[Path]:
        named_path = self.path_of(name)

        if named_path.is_dir():
            return [file_path for file_path in named_path.rglob('*') if file_path.is_file()]

        if not named_path.is_file():
            return []

        return [named_path]

    def move_contents_of(self, other: Folder) -> None:
        for moved_path in other.path.iterdir():
            self.delete_named(moved_path.name)
            moved_path.replace(self.path_of(moved_path.name))

    def delete_named(self, name: str) -> None:
        deleted_path = self.path_of(name)

        if not deleted_path.is_dir():
            deleted_path.unlink(missing_ok=True)
            return

        shutil.rmtree(deleted_path)


class PackageFolder(Folder):
    __slots__ = ()

    def __init__(self) -> None:
        super().__init__(Path(_cef_binary.__file__).absolute().parent)
