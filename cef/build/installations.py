# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import shutil
import subprocess
from abc import ABC, abstractmethod
from collections.abc import Iterator
from pathlib import Path
from typing import TypeVar

from .. import __title__
from . import _cef_binary
from .build import Build
from .downloads import BuildDownload
from .folders import Folder, PackageFolder, TemporaryFolder
from .record import Record

InstallationT = TypeVar('InstallationT', bound='Installation')


class Installation(ABC):
    """A build installed in a folder."""

    __slots__ = ('build', 'folder')

    def __init__(self, build: Build, folder: Folder) -> None:
        self.build = build
        self.folder = folder

    @classmethod
    def current(cls: type[InstallationT]) -> InstallationT:
        """The build ceffect was made with, in cef's folder."""
        build = Build(_cef_binary.NAME, _cef_binary.URL, _cef_binary.SHA1, tuple(_cef_binary.FILES))
        return cls(build, PackageFolder())

    @property
    @abstractmethod
    def libcef(self) -> str:
        """libcef's file name."""

    @property
    def installed(self) -> bool:
        return self.folder.has_file(self.libcef)

    def check(self) -> None:
        """Raises :exc:`ImportError` when the build isn't installed."""
        if not self.installed:
            raise ImportError(f"{self.build.name} isn't installed, run: python -m cef install")

    def install(self) -> None:
        """Downloads the build into the folder, nothing goes in place until its SHA1 matched."""
        with TemporaryFolder(self.folder) as downloaded:
            self.download_into(downloaded)
            self.folder.move_in(downloaded)

        self.record_files()

    def download_into(self, folder: Folder) -> None:
        BuildDownload(self.build).extract_into(folder)
        self.prepare(folder)

    def prepare(self, folder: Folder) -> None:
        """Called with the downloaded build before it goes in place."""

    def uninstall(self) -> None:
        self.unrecord_files()
        self.folder.delete_all(self.build.files)

    def files(self) -> Iterator[Path]:
        return self.folder.files_named(self.build.files)

    def record_files(self) -> None:
        if record := Record.of(__title__):
            record.list_paths(self.files())

    def unrecord_files(self) -> None:
        if record := Record.of(__title__):
            record.unlist_paths(self.files())


class WindowsInstallation(Installation):
    __slots__ = ()

    @property
    def libcef(self) -> str:
        return 'libcef.dll'


class LinuxInstallation(Installation):
    __slots__ = ()

    @property
    def libcef(self) -> str:
        return 'libcef.so'

    def prepare(self, folder: Folder) -> None:
        # libcef.so comes with 1.1 GB of debug info, the bundled build strips it too.
        self.strip_debug_info(folder.path_of(self.libcef))

    @staticmethod
    def strip_debug_info(path: Path) -> None:
        if strip := shutil.which('strip'):
            subprocess.run([strip, '--strip-unneeded', path], check=True)
