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
        return [file for name in names for file in self.files_of(name)]

    def files_of(self, name: str) -> list[Path]:
        """Returns the file ``name``, or the files inside the folder ``name``.

        Empty when neither is in this folder.
        """
        path = self.path_of(name)

        if path.is_dir():
            return [file for file in path.rglob('*') if file.is_file()]

        return [path] if path.is_file() else []

    def move_in(self, other: Folder) -> None:
        """Moves every file and folder of ``other`` into this folder.

        The ones already here with their names are replaced.
        """
        for path in other.path.iterdir():
            self.delete(path.name)
            path.replace(self.path_of(path.name))

    def delete(self, name: str) -> None:
        """Deletes the file or folder named ``name``, if it's in this folder."""
        path = self.path_of(name)

        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink(missing_ok=True)


class PackageFolder(Folder):
    """Represents the ``cef`` package's folder, where ``_cef`` is.

    CEF goes there, like next to a C++ app's executable.
    """

    __slots__ = ()

    def __init__(self) -> None:
        # Where _cef_binary.py is installed with _cef, an editable
        # install runs this file from the repository.
        super().__init__(Path(_cef_binary.__file__).absolute().parent.parent)
