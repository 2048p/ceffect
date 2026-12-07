# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import ClassVar

from .. import __title__
from . import _cef_binary
from .build import Build
from .downloads import BuildDownload
from .folders import Folder, PackageFolder
from .record import Record

__all__ = (
    'Installation',
    'LinuxInstallation',
    'PlatformInstallation',
    'WindowsInstallation',
)


class Installation:
    __slots__ = ('build', 'folder')

    libcef: ClassVar[str]

    def __init__(self, build: Build, folder: Folder) -> None:
        self.build = build
        self.folder = folder

    @classmethod
    def current(cls) -> Installation:
        return cls(
            Build(
                _cef_binary.NAME,
                _cef_binary.URL,
                _cef_binary.SHA1,
                tuple(_cef_binary.FILES),
            ),
            PackageFolder(),
        )

    @property
    def installed(self) -> bool:
        return self.folder.path_of(self.libcef).is_file()

    @property
    def files(self) -> list[Path]:
        return self.folder.files_named(self.build.files)

    def check(self) -> None:
        if not self.installed:
            raise ImportError(
                f"{self.build.name} isn't installed, run: python -m cef install",
            )

    def install(self) -> None:
        with tempfile.TemporaryDirectory(dir=self.folder.path) as temporary_path:
            download_folder = Folder(Path(temporary_path))

            BuildDownload(self.build).extract_into(download_folder)
            self.prepare(download_folder)
            self.folder.move_in(download_folder)

        self.record_files()

    def prepare(self, folder: Folder) -> None:
        pass

    def uninstall(self) -> None:
        self.unrecord_files()

        for file_name in self.build.files:
            self.folder.delete(file_name)

    def record_files(self) -> None:
        package_record = Record.of(__title__)

        if not package_record:
            return

        package_record.list_paths(self.files)

    def unrecord_files(self) -> None:
        package_record = Record.of(__title__)

        if not package_record:
            return

        package_record.unlist_paths(self.files)


class WindowsInstallation(Installation):
    __slots__ = ()

    libcef = 'libcef.dll'


class LinuxInstallation(Installation):
    __slots__ = ()

    libcef = 'libcef.so'

    def prepare(self, folder: Folder) -> None:
        strip_path = shutil.which('strip')

        if not strip_path:
            return

        subprocess.run(
            [strip_path, '--strip-unneeded', folder.path_of(self.libcef)],
            check=True,
        )


if sys.platform == 'win32':
    PlatformInstallation: type[Installation] = WindowsInstallation
else:
    PlatformInstallation = LinuxInstallation
