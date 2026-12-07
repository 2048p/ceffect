# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import csv
import shutil
import subprocess
import sys
import tarfile
import tempfile
from collections.abc import Iterable, Iterator
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path
from tarfile import TarFile, TarInfo
from typing import ClassVar

from . import __title__, _cef_binary

__all__ = (
    'Binary',
    'BinaryDistribution',
    'LinuxBinary',
    'Package',
    'PackageRecord',
    'WindowsBinary',
)


class Binary:
    __slots__ = ('distribution', 'package')

    libcef_name: ClassVar[str]

    def __init__(self, distribution: BinaryDistribution, package: Package) -> None:
        self.distribution = distribution
        self.package = package

    @staticmethod
    def for_this_platform() -> Binary:
        if sys.platform == 'win32':
            return WindowsBinary(BinaryDistribution.built_with(), Package.of_cef())

        return LinuxBinary(BinaryDistribution.built_with(), Package.of_cef())

    @property
    def is_downloaded(self) -> bool:
        return self.package.has_file(self.libcef_name)

    def raise_if_missing(self) -> None:
        if self.is_downloaded:
            return

        raise ImportError(f"{self.distribution.name} isn't downloaded, run: python -m cef install")

    def download(self) -> None:
        with tempfile.TemporaryDirectory(dir=self.package.path) as download_folder:
            self.download_files_into(Path(download_folder))

        self.record_files()

    def delete(self) -> None:
        self.unrecord_files()
        self.delete_files()

    def download_files_into(self, download_path: Path) -> None:
        self.distribution.extract_files_into(download_path)
        self.prepare_files_in(download_path)
        self.package.move_files_from(download_path)

    def prepare_files_in(self, download_path: Path) -> None:
        pass

    def record_files(self) -> None:
        self.package.record_files(self.distribution.file_names)

    def unrecord_files(self) -> None:
        self.package.unrecord_files(self.distribution.file_names)

    def delete_files(self) -> None:
        self.package.delete_files(self.distribution.file_names)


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


class BinaryDistribution:
    __slots__ = ('file_names', 'name', 'sha1', 'url')

    def __init__(self, name: str, url: str, sha1: str, file_names: tuple[str, ...]) -> None:
        self.name = name
        self.url = url
        self.sha1 = sha1
        self.file_names = file_names

    @classmethod
    def built_with(cls) -> BinaryDistribution:
        return cls(_cef_binary.NAME, _cef_binary.URL, _cef_binary.SHA1, tuple(_cef_binary.FILE_NAMES))

    def extract_files_into(self, folder_path: Path) -> None:
        archive_path = self.download_archive_into(folder_path)

        with tarfile.open(archive_path) as archive:
            self.extract_binary_members(archive, folder_path)

        archive_path.unlink()

    def download_archive_into(self, folder_path: Path) -> Path:
        import pooch

        return Path(pooch.retrieve(self.url, f'sha1:{self.sha1}', path=folder_path, progressbar=True))

    def extract_binary_members(self, archive: TarFile, folder_path: Path) -> None:
        if not hasattr(tarfile, 'data_filter'):
            archive.extractall(folder_path, self.binary_members(archive))
            return

        archive.extractall(folder_path, self.binary_members(archive), filter='data')

    def binary_members(self, archive: TarFile) -> Iterator[TarInfo]:
        for member in archive:
            name_parts = member.name.split('/')

            if len(name_parts) < 3:
                continue

            if '..' in name_parts:
                continue

            if name_parts[1] not in ('Release', 'Resources'):
                continue

            if name_parts[2] not in self.file_names:
                continue

            if not member.isfile() and not member.isdir():
                continue

            member.name = '/'.join(name_parts[2:])

            yield member


class Package:
    __slots__ = ('path',)

    def __init__(self, path: Path) -> None:
        self.path = path

    @classmethod
    def of_cef(cls) -> Package:
        return cls(Path(__file__).parent)

    def has_file(self, name: str) -> bool:
        return (self.path / name).is_file()

    def move_files_from(self, folder_path: Path) -> None:
        for moved_path in folder_path.iterdir():
            self.delete_files([moved_path.name])
            moved_path.replace(self.path / moved_path.name)

    def delete_files(self, names: Iterable[str]) -> None:
        for name in names:
            self.delete_path(self.path / name)

    def delete_path(self, path: Path) -> None:
        if not path.is_dir():
            path.unlink(missing_ok=True)
            return

        shutil.rmtree(path)

    def file_paths(self, names: Iterable[str]) -> list[Path]:
        file_paths: list[Path] = []

        for name in names:
            file_paths += self.file_paths_in(self.path / name)

        return file_paths

    def file_paths_in(self, path: Path) -> list[Path]:
        if path.is_dir():
            return [file_path for file_path in path.rglob('*') if file_path.is_file()]

        if not path.is_file():
            return []

        return [path]

    def record_files(self, names: Iterable[str]) -> None:
        package_record = PackageRecord.of(__title__)

        if not package_record:
            return

        package_record.add(self.file_paths(names))

    def unrecord_files(self, names: Iterable[str]) -> None:
        package_record = PackageRecord.of(__title__)

        if not package_record:
            return

        package_record.remove(self.file_paths(names))


class PackageRecord:
    __slots__ = ('path',)

    def __init__(self, path: Path) -> None:
        self.path = path

    @classmethod
    def of(cls, package_name: str) -> PackageRecord | None:
        try:
            package = distribution(package_name)
        except PackageNotFoundError:
            return None

        if not package.files:
            return None

        for package_file in package.files:
            if package_file.name != 'RECORD':
                continue

            return cls(Path(str(package.locate_file(package_file))))

        return None

    @property
    def site_packages_path(self) -> Path:
        return self.path.parent.parent

    def add(self, file_paths: list[Path]) -> None:
        added_names = self.names_of(file_paths)
        added_rows = [[added_name, '', ''] for added_name in sorted(added_names)]

        self.write_rows(self.rows_without(added_names) + added_rows)

    def remove(self, file_paths: list[Path]) -> None:
        self.write_rows(self.rows_without(self.names_of(file_paths)))

    def names_of(self, file_paths: list[Path]) -> set[str]:
        return {file_path.relative_to(self.site_packages_path).as_posix() for file_path in file_paths}

    def rows_without(self, names: set[str]) -> list[list[str]]:
        with self.path.open(newline='') as record_file:
            return [record_row for record_row in csv.reader(record_file) if record_row[0] not in names]

    def write_rows(self, rows: list[list[str]]) -> None:
        with self.path.open('w', newline='') as record_file:
            csv.writer(record_file, lineterminator='\n').writerows(rows)
