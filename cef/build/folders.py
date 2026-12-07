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
        """Returns the path of the file or folder ``name`` in this folder."""
        return self.path / name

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
        return [file_path for file_name in names for file_path in self.files_of(file_name)]

    def files_of(self, name: str) -> list[Path]:
        """Returns the file ``name``, or the files inside the folder ``name``.

        Empty when neither is in this folder.
        """
        found_path = self.path_of(name)

        if found_path.is_dir():
            return [file_path for file_path in found_path.rglob('*') if file_path.is_file()]

        if not found_path.is_file():
            return []

        return [found_path]

    def move_in(self, other: Folder) -> None:
        """Moves every file and folder of ``other`` into this folder.

        The ones already here with their names are replaced.
        """
        for moved_path in other.path.iterdir():
            self.delete(moved_path.name)
            moved_path.replace(self.path_of(moved_path.name))

    def delete(self, name: str) -> None:
        """Deletes the file or folder named ``name``, if it's in this folder."""
        deleted_path = self.path_of(name)

        if not deleted_path.is_dir():
            deleted_path.unlink(missing_ok=True)
            return

        shutil.rmtree(deleted_path)


class PackageFolder(Folder):
    """Represents the ``cef`` package's folder, where ``_cef`` is.

    CEF goes there, like next to a C++ app's executable.
    """

    __slots__ = ()

    def __init__(self) -> None:
        super().__init__(Path(_cef_binary.__file__).absolute().parent.parent)
