# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import copy
import tarfile
from pathlib import Path
from tarfile import TarFile, TarInfo

from .build import Build
from .folders import Folder

__all__ = (
    'ArchiveDownload',
    'BuildDownload',
    'Download',
)


class Download:
    __slots__ = ('sha1', 'url')

    def __init__(self, url: str, sha1: str) -> None:
        self.url = url
        self.sha1 = sha1

    def save_into(self, folder: Folder) -> Path:
        import pooch

        return Path(
            pooch.retrieve(
                self.url,
                f'sha1:{self.sha1}',
                path=folder.path,
                progressbar=True,
            )
        )


class ArchiveDownload(Download):
    __slots__ = ()

    def extract_into(self, folder: Folder) -> None:
        archive_path = self.save_into(folder)

        with tarfile.open(archive_path) as archive_file:
            self.extract_members(archive_file, folder)

        archive_path.unlink()

    def extract_members(self, archive_file: TarFile, folder: Folder) -> None:
        if not hasattr(tarfile, 'data_filter'):
            archive_file.extractall(folder.path, self.members(archive_file, str(folder.path)))
            return

        archive_file.extractall(folder.path, filter=self.member_to_extract)

    def members(self, archive_file: TarFile, extract_path: str) -> list[TarInfo]:
        return list(
            filter(None, (self.member_to_extract(member, extract_path) for member in archive_file))
        )

    def member_to_extract(self, member: TarInfo, extract_path: str) -> TarInfo | None:
        if hasattr(tarfile, 'data_filter'):
            return tarfile.data_filter(member, extract_path)

        if not member.isfile() and not member.isdir():
            return None

        return member


class BuildDownload(ArchiveDownload):
    __slots__ = ('files',)

    def __init__(self, build: Build) -> None:
        super().__init__(build.url, build.sha1)

        self.files = build.files

    def member_to_extract(self, member: TarInfo, extract_path: str) -> TarInfo | None:
        name_parts = member.name.split('/')

        if len(name_parts) < 3:
            return None

        if name_parts[1] not in ('Release', 'Resources'):
            return None

        if name_parts[2] not in self.files:
            return None

        member = copy.copy(member)
        member.name = '/'.join(name_parts[2:])

        return super().member_to_extract(member, extract_path)
