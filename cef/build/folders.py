# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import shutil
import tempfile
from collections.abc import Iterable
from pathlib import Path

from . import _cef_binary

__all__ = (
    'Folder',
    'TemporaryFolder',
    'PackageFolder',
)


class Folder:
    """Represents a folder of files and folders, each found by its name.

    Attributes
    -----------
    path: :class:`pathlib.Path`
        The folder's path.
    """

    __slots__ = ('path',)

    def __init__(self, path: Path) -> None:
        self.path = path

    def path_of(self, name: str) -> Path:
        """Returns the path of the file or folder named ``name`` in this folder."""
        return self.path / name

    def has_file(self, name: str) -> bool:
        """Returns whether this folder has a file named ``name``."""
        return self.path_of(name).is_file()

    def files_named(self, names: Iterable[str]) -> list[Path]:
        """Returns the files named, and the files inside the folders named.

        Parameters
        -----------
        names: Iterable[:class:`str`]
            The names of the files and folders.

        Returns
        --------
        List[:class:`pathlib.Path`]
            The files found, names that aren't in this folder are skipped.
        """
        files: list[Path] = []

        for name in names:
            yield from self.files_at(self.path_of(name))

    @staticmethod
    def files_at(path: Path) -> Iterator[Path]:
        """path if it's a file, the files in it if it's a folder."""
        if path.is_dir():
            return (child for child in path.rglob('*') if child.is_file())

        return iter((path,) if path.is_file() else ())

    def move_in(self, other: 'Folder') -> None:
        """Moves other's files and folders in, replacing the ones with their names."""
        for path in other.path.iterdir():
            self.replace(path)

    def replace(self, path: Path) -> None:
        self.delete(path.name)
        path.replace(self.path_of(path.name))

    def delete_all(self, names: Iterable[str]) -> None:
        for name in names:
            self.delete(name)

    def delete(self, name: str) -> None:
        if self.path_of(name).is_dir():
            shutil.rmtree(self.path_of(name))
        else:
            self.path_of(name).unlink(missing_ok=True)


class TemporaryFolder(Folder):
    """A folder inside another, so its files move out with a rename, deleted when its with block ends."""

    __slots__ = ('directory',)

    def __init__(self, parent: Folder) -> None:
        self.directory = tempfile.TemporaryDirectory(dir=parent.path)
        super().__init__(Path(self.directory.name))

    def __enter__(self) -> 'TemporaryFolder':
        return self

    def __exit__(self, *exception: object) -> None:
        self.directory.cleanup()


class PackageFolder(Folder):
    """cef's folder, next to _cef like next to a C++ app's executable."""

    __slots__ = ()

    def __init__(self) -> None:
        # Where _cef_binary.py is installed with _cef, an editable install runs this file from the repository.
        super().__init__(Path(_cef_binary.__file__).absolute().parent.parent)
