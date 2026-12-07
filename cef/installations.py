# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import ClassVar

from . import __title__
from .distributions import BinaryDistribution
from .downloads import DistributionDownload
from .folders import Folder, PackageFolder
from .records import PackageRecord

__all__ = (
    'Installation',
    'LinuxInstallation',
    'PlatformInstallation',
    'WindowsInstallation',
)


class Installation:
    __slots__ = ('distribution', 'folder')

    libcef_name: ClassVar[str]

    def __init__(self, distribution: BinaryDistribution, folder: Folder) -> None:
        self.distribution = distribution
        self.folder = folder

    @classmethod
    def in_package(cls) -> Installation:
        return cls(BinaryDistribution.built_with(), PackageFolder())

    @property
    def is_installed(self) -> bool:
        return self.folder.path_of(self.libcef_name).is_file()

    @property
    def installed_file_paths(self) -> list[Path]:
        return self.folder.file_paths_named(self.distribution.file_names)

    def raise_if_missing(self) -> None:
        if self.is_installed:
            return

        raise ImportError(f"{self.distribution.name} isn't installed, run: python -m cef install")

    def install(self) -> None:
        with tempfile.TemporaryDirectory(dir=self.folder.path) as temporary_path:
            download_folder = Folder(Path(temporary_path))

            DistributionDownload(self.distribution).extract_into(download_folder)
            self.prepare_download(download_folder)
            self.folder.move_contents_of(download_folder)

        self.add_to_record()

    def prepare_download(self, download_folder: Folder) -> None:
        pass

    def uninstall(self) -> None:
        self.remove_from_record()

        for file_name in self.distribution.file_names:
            self.folder.delete_named(file_name)

    def add_to_record(self) -> None:
        package_record = PackageRecord.of_package(__title__)

        if not package_record:
            return

        package_record.add_paths(self.installed_file_paths)

    def remove_from_record(self) -> None:
        package_record = PackageRecord.of_package(__title__)

        if not package_record:
            return

        package_record.remove_paths(self.installed_file_paths)


class WindowsInstallation(Installation):
    __slots__ = ()

    libcef_name = 'libcef.dll'


class LinuxInstallation(Installation):
    __slots__ = ()

    libcef_name = 'libcef.so'

    def prepare_download(self, download_folder: Folder) -> None:
        strip_path = shutil.which('strip')

        if not strip_path:
            return

        subprocess.run(
            [strip_path, '--strip-unneeded', download_folder.path_of(self.libcef_name)],
            check=True,
        )


PlatformInstallation: type[Installation] = LinuxInstallation

if sys.platform == 'win32':
    PlatformInstallation = WindowsInstallation
