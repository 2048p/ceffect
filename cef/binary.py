# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

from collections.abc import Iterator
from csv import reader, writer
from pathlib import Path
from shutil import rmtree, which
from subprocess import check_call
from sys import platform
from tarfile import TarFile, TarInfo
from tempfile import TemporaryDirectory
from typing import ClassVar

from . import __title__
from ._cef_binary import FILE_NAMES, NAME, SHA1, URL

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
        self.name = NAME
        self.url = URL
        self.sha1 = SHA1
        self.file_names = FILE_NAMES
        self.path = Path(__file__).parent

    @staticmethod
    def for_this_platform() -> Binary:
        if platform == 'win32':
            return WindowsBinary()

        return LinuxBinary()

    @property
    def is_downloaded(self) -> bool:
        return (self.path / self.libcef_name).is_file()

    def raise_if_missing(self) -> None:
        if self.is_downloaded:
            return

        raise ImportError(f"{self.name} isn't downloaded, run: python -m cef install")

    def download(self) -> None:
        with TemporaryDirectory(dir=self.path) as download_folder:
            download_path = Path(download_folder)

            self.extract_files_into(download_path)
            self.prepare_files_in(download_path)
            self.move_files_from(download_path)

        package_record = PackageRecord.next_to(self.path)

        if not package_record:
            return

        package_record.add(self.file_paths())

    def delete(self) -> None:
        package_record = PackageRecord.next_to(self.path)

        if package_record:
            package_record.remove(self.file_paths())

        for file_name in self.file_names:
            self.delete_file(self.path / file_name)

    def extract_files_into(self, download_path: Path) -> None:
        from pooch import retrieve

        archive_path = retrieve(
            url=self.url,
            known_hash=f'sha1:{self.sha1}',
            path=download_path,
            progressbar=True,
        )

        with TarFile.open(archive_path) as archive:
            if not hasattr(TarFile, 'extraction_filter'):
                archive.extractall(download_path, self.files_in_archive(archive))
                return

            archive.extractall(download_path, self.files_in_archive(archive), filter='data')

    def files_in_archive(self, archive: TarFile) -> Iterator[TarInfo]:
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
            file_path = self.path / file_name

            self.delete_file(file_path)
            (download_path / file_name).replace(file_path)

    def delete_file(self, file_path: Path) -> None:
        if file_path.is_dir():
            rmtree(file_path)
            return

        file_path.unlink(missing_ok=True)

    def file_paths(self) -> list[Path]:
        file_paths: list[Path] = []

        for file_name in self.file_names:
            file_path = self.path / file_name

            if file_path.is_file():
                file_paths.append(file_path)
                continue

            file_paths += [
                folder_file_path
                for folder_file_path in file_path.rglob('*')
                if folder_file_path.is_file()
            ]

        return file_paths


class WindowsBinary(Binary):
    __slots__ = ()

    libcef_name = 'libcef.dll'


class LinuxBinary(Binary):
    __slots__ = ()

    libcef_name = 'libcef.so'

    def prepare_files_in(self, download_path: Path) -> None:
        strip_path = which('strip')

        if not strip_path:
            return

        check_call([strip_path, '--strip-unneeded', download_path / self.libcef_name])


class PackageRecord:
    __slots__ = ('path', 'rows')

    def __init__(self, path: Path) -> None:
        self.path = path

        with path.open(newline='') as record_file:
            self.rows = {record_row[0]: record_row for record_row in reader(record_file)}

    @classmethod
    def next_to(cls, package_path: Path) -> PackageRecord | None:
        for record_path in package_path.parent.glob(f'{__title__}-*.dist-info/RECORD'):
            return cls(record_path)

        return None

    def add(self, file_paths: list[Path]) -> None:
        site_packages_path = self.path.parent.parent

        for file_path in file_paths:
            file_name = file_path.relative_to(site_packages_path).as_posix()

            self.rows[file_name] = [file_name, '', '']

        self.save()

    def remove(self, file_paths: list[Path]) -> None:
        site_packages_path = self.path.parent.parent

        for file_path in file_paths:
            self.rows.pop(file_path.relative_to(site_packages_path).as_posix(), None)

        self.save()

    def save(self) -> None:
        with self.path.open('w', newline='') as record_file:
            writer(record_file, lineterminator='\n').writerows(self.rows.values())
