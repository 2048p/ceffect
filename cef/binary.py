# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

from csv import writer
from pathlib import Path
from shutil import which
from subprocess import CalledProcessError, Popen
from sys import platform
from tarfile import TarFile, TarInfo
from tempfile import TemporaryDirectory

from . import __title__
from ._cef_binary import FILE_NAMES, NAME, SHA1, URL

__all__ = (
    'Archive',
    'Binary',
    'Download',
    'Strip',
)


class Download(TemporaryDirectory[str]):
    def __enter__(self) -> str:
        from pooch import retrieve

        return \
            retrieve(
                url=URL,
                known_hash=f'sha1:{SHA1}',
                path=super().__enter__(),
                progressbar=True,
            )


class Archive(TarFile):
    def extract_runtime_files(self, path: Path) -> list[TarInfo]:
        members = self._runtime_members()

        self.extractall(path, members)

        return members

    def _runtime_members(self) -> list[TarInfo]:
        return \
            [
                self._moved_to_root(member)
                for member in self.getmembers()
                if self._is_runtime_file(member)
            ]

    def _is_runtime_file(self, member: TarInfo) -> bool:
        name_parts = member.name.split('/')

        if not member.isfile():
            return False

        if name_parts[1] not in ('Release', 'Resources'):
            return False

        return name_parts[2] in FILE_NAMES

    def _moved_to_root(self, member: TarInfo) -> TarInfo:
        member.name = '/'.join(member.name.split('/')[2:])

        return member


class Strip(Popen[bytes]):
    def __init__(self, file_path: Path) -> None:
        super().__init__(
            args=['strip', '--strip-unneeded', file_path],
        )


class Binary:
    __slots__ = ('path',)

    def __init__(self) -> None:
        self.path = Path(__file__).parent

    @property
    def is_downloaded(self) -> bool:
        return all((self.path / file_name).exists() for file_name in FILE_NAMES)

    def raise_if_missing(self) -> None:
        if self.is_downloaded:
            return

        raise ImportError(f"{NAME} isn't downloaded, run: python -m cef install")

    def install_runtime_files(self, archive: Archive) -> None:
        members = archive.extract_runtime_files(self.path)

        if platform == 'linux' and which('strip'):
            strip = Strip(self.path / 'libcef.so')

            if strip.wait():
                raise CalledProcessError(strip.returncode, strip.args)
        
        record_path = next(self.path.parent.glob(f'{__title__}-*.dist-info/RECORD'), None)
        
        if not record_path:
            return

        with record_path.open('a', newline='') as record_file:
            record = writer(record_file, lineterminator='\n')

            record.writerows(
                [f'{self.path.name}/{member.name}', '', '']
                for member in members
            )
