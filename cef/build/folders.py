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
            path = self.path_of(name)

            if path.is_dir():
                files.extend(inside for inside in path.rglob('*') if inside.is_file())
            elif path.is_file():
                files.append(path)

        return files

    def move_in(self, other: Folder) -> None:
        """Moves every file and folder of ``other`` into this folder, replacing the ones with their names."""
        for path in other.path.iterdir():
            self.delete(path.name)
            path.replace(self.path_of(path.name))

    def delete_all(self, names: Iterable[str]) -> None:
        """Deletes the files and folders named, names that aren't in this folder are skipped."""
        for name in names:
            self.delete(name)

    def delete(self, name: str) -> None:
        """Deletes the file or folder named ``name``, if it's in this folder."""
        path = self.path_of(name)

        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()


class PackageFolder(Folder):
    """Represents the ``cef`` package's folder, where ``_cef`` is.

    CEF goes there, like next to a C++ app's executable.
    """

    __slots__ = ()

    def __init__(self) -> None:
        # Where _cef_binary.py is installed with _cef, an editable install runs this file from the repository.
        super().__init__(Path(_cef_binary.__file__).absolute().parent.parent)
