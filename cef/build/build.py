# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import shutil
import tempfile
from abc import ABC, abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar

from . import _cef_binary
from .archive import Archive
from .record import Record

# Next to _cef, which _cef_binary.py is installed with. An editable install runs this file from the repository.
FOLDER = Path(_cef_binary.__file__).absolute().parent.parent

BuildT = TypeVar('BuildT', bound='Build')


@dataclass(frozen=True, slots=True)
class Build(ABC):
    """A CEF binary distribution: the files a CEF app needs next to it.

    Attributes
    ----------
    name: str
        ``cef_binary_<version>_<platform>``.
    archive: Archive
        Where it's downloaded from.
    files: tuple[str, ...]
        CEF's binaries and resources, as CEF's CMake lists them.
    folder: Path
        Where they go, like next to a C++ app's executable.
    """

    name: str
    archive: Archive
    files: tuple[str, ...]
    folder: Path = FOLDER

    @classmethod
    def current(cls: type[BuildT]) -> BuildT:
        """The build ceffect was made with."""
        return cls(_cef_binary.NAME, Archive(_cef_binary.URL, _cef_binary.SHA1), tuple(_cef_binary.FILES))

    @property
    @abstractmethod
    def libcef(self) -> str:
        """libcef's file name."""

    @property
    def installed(self) -> bool:
        return (self.folder / self.libcef).is_file()

    def check(self) -> None:
        """Raises :exc:`ImportError` when the build isn't installed."""
        if not self.installed:
            raise ImportError(f"{self.name} isn't installed, run: python -m cef install")

    def install(self) -> None:
        """Downloads the build into :attr:`folder`, nothing goes in place until its SHA1 matched."""
        with tempfile.TemporaryDirectory(dir=self.folder) as temporary:
            downloaded = Path(temporary)

            self.archive.extract(downloaded, self.files)
            self.prepare(downloaded)

            for path in downloaded.iterdir():
                self.remove(self.folder / path.name)
                path.replace(self.folder / path.name)

        if record := Record.find('ceffect'):
            record.add(self.paths())

    def prepare(self, folder: Path) -> None:
        """Called with the downloaded files before they go in place."""

    def uninstall(self) -> None:
        """Removes the build from :attr:`folder`."""
        if record := Record.find('ceffect'):
            record.remove(self.paths())

        for name in self.files:
            self.remove(self.folder / name)

    def paths(self) -> Iterator[Path]:
        """The build's files in :attr:`folder`."""
        for name in self.files:
            path = self.folder / name

            if path.is_dir():
                yield from (child for child in path.rglob('*') if child.is_file())
            elif path.is_file():
                yield path

    @staticmethod
    def remove(path: Path) -> None:
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink(missing_ok=True)
