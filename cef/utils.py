# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import csv
import shutil
import subprocess
import tarfile
from collections.abc import Collection, Iterator
from pathlib import Path
from tarfile import TarFile, TarInfo

__all__ = (
    'PackageRecord',
    'delete_path',
    'download_file',
    'extract_tar_folders',
    'file_paths_in',
    'move_path',
    'strip_symbols',
)


def download_file(url: str, sha1: str, folder_path: Path) -> Path:
    import pooch

    known_hash = f'sha1:{sha1}'

    return Path(pooch.retrieve(url, known_hash, path=folder_path, progressbar=True))


def extract_tar_folders(
    archive_path: Path,
    folder_names: Collection[str],
    kept_names: Collection[str],
    extract_path: Path,
) -> None:
    with tarfile.open(archive_path) as archive:
        members = tar_folder_members(archive, folder_names, kept_names)

        extract_tar_members(archive, members, extract_path)


def tar_folder_members(archive: TarFile, folder_names: Collection[str], kept_names: Collection[str]) -> Iterator[TarInfo]:
    for member in archive:
        if '..' in member.name:
            continue

        name_parts = member.name.split('/')

        if len(name_parts) < 3:
            continue

        if name_parts[1] not in folder_names:
            continue

        if name_parts[2] not in kept_names:
            continue

        if not member.isfile() and not member.isdir():
            continue

        member.name = '/'.join(name_parts[2:])

        yield member


def extract_tar_members(archive: TarFile, members: Iterator[TarInfo], extract_path: Path) -> None:
    if not hasattr(tarfile, 'data_filter'):
        archive.extractall(extract_path, members)
        return

    archive.extractall(extract_path, members, filter='data')


def strip_symbols(file_path: Path) -> None:
    strip_path = shutil.which('strip')

    if not strip_path:
        return

    subprocess.run([strip_path, '--strip-unneeded', file_path], check=True)


def move_path(path: Path, folder_path: Path) -> None:
    moved_path = folder_path / path.name

    delete_path(moved_path)
    path.replace(moved_path)


def delete_path(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
        return

    path.unlink(missing_ok=True)


def file_paths_in(path: Path) -> list[Path]:
    if path.is_file():
        return [path]

    return [file_path for file_path in path.rglob('*') if file_path.is_file()]


class PackageRecord:
    __slots__ = ('path', 'rows')

    def __init__(self, path: Path) -> None:
        self.path = path

        with path.open(newline='') as record_file:
            self.rows = {record_row[0]: record_row for record_row in csv.reader(record_file)}

    @classmethod
    def find(cls, site_packages_path: Path, distribution_name: str) -> PackageRecord | None:
        record_paths = site_packages_path.glob(f'{distribution_name}-*.dist-info/RECORD')

        for record_path in record_paths:
            return cls(record_path)

        return None

    def add(self, file_path: Path) -> None:
        file_name = self.name_of(file_path)

        self.rows[file_name] = [file_name, '', '']

    def remove(self, file_path: Path) -> None:
        file_name = self.name_of(file_path)

        self.rows.pop(file_name, None)

    def name_of(self, file_path: Path) -> str:
        site_packages_path = self.path.parent.parent

        return file_path.relative_to(site_packages_path).as_posix()

    def save(self) -> None:
        with self.path.open('w', newline='') as record_file:
            csv.writer(record_file, lineterminator='\n').writerows(self.rows.values())
