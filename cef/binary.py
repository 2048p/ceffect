# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import csv
import shutil
import subprocess
import sys
import tarfile
import tempfile
from collections.abc import Iterator
from pathlib import Path
from tarfile import TarFile, TarInfo
from typing import ClassVar

from . import __title__, _cef_binary

__all__ = (
    'Binary',
    'LinuxBinary',
    'PackageRecord',
    'WindowsBinary',
)


class Binary:
    __slots__ = ('file_names', 'name', 'path', 'sha1', 'url')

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
            file_paths += self.file_paths_in(self.path / file_name)

        return file_paths

    def raise_if_missing(self) -> None:
        if self.is_downloaded:
            return

        raise ImportError(f"{self.name} isn't downloaded, run: python -m cef install")

    def download(self) -> None:
        with tempfile.TemporaryDirectory(dir=self.path) as download_folder:
            self.download_files_into(Path(download_folder))

        self.record_files()

    def delete(self) -> None:
        self.unrecord_files()

        for file_name in self.file_names:
            self.delete_path(self.path / file_name)

    def download_files_into(self, download_path: Path) -> None:
        with TarFile.open(self.download_archive_into(download_path)) as archive:
            self.extract_files(archive, download_path)

        self.prepare_files_in(download_path)
        self.move_files_from(download_path)

    def download_archive_into(self, download_path: Path) -> str:
        import pooch

        return pooch.retrieve(self.url, f'sha1:{self.sha1}', path=download_path, progressbar=True)

    def extract_files(self, archive: TarFile, download_path: Path) -> None:
        if not hasattr(tarfile, 'data_filter'):
            archive.extractall(download_path, self.file_members(archive))
            return

        archive.extractall(download_path, self.file_members(archive), filter='data')

    def file_members(self, archive: TarFile) -> Iterator[TarInfo]:
        for member in archive:
            if '..' in member.name:
                continue

            name_parts = member.name.split('/')

            if len(name_parts) < 3:
                continue

            if name_parts[1] not in ('Release', 'Resources'):
                continue

            if name_parts[2] not in self.file_names:
                continue

            if not member.isfile() and not member.isdir():
                continue

            member.name = '/'.join(name_parts[2:])

            yield member

    def prepare_files_in(self, download_path: Path) -> None:
        pass

    def move_files_from(self, download_path: Path) -> None:
        for file_name in self.file_names:
            self.delete_path(self.path / file_name)
            (download_path / file_name).replace(self.path / file_name)

    def delete_path(self, path: Path) -> None:
        if path.is_dir():
            shutil.rmtree(path)
            return

        path.unlink(missing_ok=True)

    def file_paths_in(self, path: Path) -> list[Path]:
        if path.is_file():
            return [path]

        return [file_path for file_path in path.rglob('*') if file_path.is_file()]

    def record_files(self) -> None:
        package_record = PackageRecord.next_to(self.path)

        if not package_record:
            return

        for file_path in self.file_paths:
            package_record.add(file_path)

        package_record.save()

    def unrecord_files(self) -> None:
        package_record = PackageRecord.next_to(self.path)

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
        strip_path = shutil.which('strip')

        if not strip_path:
            return

        subprocess.run([strip_path, '--strip-unneeded', download_path / self.libcef_name], check=True)


class PackageRecord:
    __slots__ = ('path', 'rows')

    def __init__(self, path: Path) -> None:
        self.path = path

        with path.open(newline='') as record_file:
            self.rows = {record_row[0]: record_row for record_row in csv.reader(record_file)}

    @classmethod
    def next_to(cls, package_path: Path) -> PackageRecord | None:
        for record_path in package_path.parent.glob(f'{__title__}-*.dist-info/RECORD'):
            return cls(record_path)

        return None

    def add(self, file_path: Path) -> None:
        file_name = self.name_of(file_path)

        self.rows[file_name] = [file_name, '', '']

    def remove(self, file_path: Path) -> None:
        self.rows.pop(self.name_of(file_path), None)

    def name_of(self, file_path: Path) -> str:
        return file_path.relative_to(self.path.parent.parent).as_posix()

    def save(self) -> None:
        with self.path.open('w', newline='') as record_file:
            csv.writer(record_file, lineterminator='\n').writerows(self.rows.values())
