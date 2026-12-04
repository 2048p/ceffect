# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import tempfile
from abc import ABC, abstractmethod
from pathlib import Path
from typing import TypeVar

from .. import __title__
from . import _cef_binary
from .build import Build
from .download import Download
from .folder import Folder
from .record import Record

# Next to _cef, which _cef_binary.py is installed with. An editable install runs this file from the repository.
PACKAGE = Path(_cef_binary.__file__).absolute().parent.parent

InstallationT = TypeVar('InstallationT', bound='Installation')


class Installation(ABC):
    """A build installed in a folder, like next to a C++ app's executable."""

    __slots__ = ('build', 'folder')

    def __init__(self, build: Build, folder: Folder) -> None:
        self.build = build
        self.folder = folder

    @classmethod
    def current(cls: type[InstallationT]) -> InstallationT:
        """The build ceffect was made with, in the package."""
        build = Build(_cef_binary.NAME, _cef_binary.URL, _cef_binary.SHA1, tuple(_cef_binary.FILES))

        return cls(build, Folder(PACKAGE))

    @property
    @abstractmethod
    def libcef(self) -> str:
        """libcef's file name."""

    @property
    def installed(self) -> bool:
        return self.folder.has(self.libcef)

    def check(self) -> None:
        """Raises :exc:`ImportError` when the build isn't installed."""
        if not self.installed:
            raise ImportError(f"{self.build.name} isn't installed, run: python -m cef install")

    def install(self) -> None:
        """Downloads the build into the folder, nothing goes in place until its SHA1 matched."""
        with tempfile.TemporaryDirectory(dir=self.folder.path) as temporary:
            downloaded = Path(temporary)

            Download(self.build).extract(downloaded)
            self.prepare(downloaded)
            self.folder.take(downloaded)

        if record := Record.find(__title__):
            record.add(self.folder.files(self.build.files))

    def prepare(self, folder: Path) -> None:
        """Called with the downloaded files before they go in place."""

    def uninstall(self) -> None:
        """Removes the build from the folder."""
        if record := Record.find(__title__):
            record.remove(self.folder.files(self.build.files))

        self.folder.remove(self.build.files)
