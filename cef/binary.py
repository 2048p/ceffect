# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import sys
import tempfile
from pathlib import Path
from typing import ClassVar

from . import __title__, _cef_binary, utils

__all__ = (
    'Binary',
    'LinuxBinary',
    'WindowsBinary',
)


class Binary:
    __slots__ = ('file_names', 'name', 'path', 'sha1', 'url')

    archive_folder_names: ClassVar[tuple[str, ...]] = ('Release', 'Resources')
    libcef_name: ClassVar[str]

    def __init__(self) -> None:
        self.name = _cef_binary.NAME
        self.url = _cef_binary.URL
        self.sha1 = _cef_binary.SHA1
        self.file_names = _cef_binary.FILE_NAMES
        self.path = Path(__file__).parent

    @staticmethod
    def for_this_platform() -> Binary:
        if sys.platform == 'win32':
            return WindowsBinary()

        return LinuxBinary()

    @property
    def is_downloaded(self) -> bool:
        return (self.path / self.libcef_name).is_file()

    @property
    def file_paths(self) -> list[Path]:
        file_paths: list[Path] = []

        for file_name in self.file_names:
            file_paths += utils.file_paths_in(self.path / file_name)

        return file_paths

    def raise_if_missing(self) -> None:
        if self.is_downloaded:
            return

        raise ImportError(f"{self.name} isn't downloaded, run: python -m cef install")

    def download(self) -> None:
        with tempfile.TemporaryDirectory(dir=self.path) as download_folder:
            self.download_into(Path(download_folder))

        self.record_files()

    def download_into(self, download_path: Path) -> None:
        archive_path = utils.download_file(self.url, self.sha1, download_path)

        utils.extract_tar_folders(archive_path, self.archive_folder_names, self.file_names, download_path)
        self.prepare_files_in(download_path)

        for file_name in self.file_names:
            utils.move_path(download_path / file_name, self.path)

    def prepare_files_in(self, download_path: Path) -> None:
        pass

    def delete(self) -> None:
        self.unrecord_files()

        for file_name in self.file_names:
            utils.delete_path(self.path / file_name)

    def record_files(self) -> None:
        package_record = utils.PackageRecord.find(self.path.parent, __title__)

        if not package_record:
            return

        for file_path in self.file_paths:
            package_record.add(file_path)

        package_record.save()

    def unrecord_files(self) -> None:
        package_record = utils.PackageRecord.find(self.path.parent, __title__)

        if not package_record:
            return

        for file_path in self.file_paths:
            package_record.remove(file_path)

        package_record.save()


class WindowsBinary(Binary):
    __slots__ = ()

    libcef_name = 'libcef.dll'


class LinuxBinary(Binary):
    __slots__ = ()

    libcef_name = 'libcef.so'

    def prepare_files_in(self, download_path: Path) -> None:
        utils.strip_symbols(download_path / self.libcef_name)
