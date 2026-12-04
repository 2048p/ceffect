# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import tarfile
from pathlib import Path, PurePosixPath

from .build import Build
from .folders import Folder


class Download:
    """A file at a URL, checked against its SHA1."""

    __slots__ = ('url', 'sha1')

    def __init__(self, url: str, sha1: str) -> None:
        self.url = url
        self.sha1 = sha1

    def save_into(self, folder: Folder) -> Path:
        """Downloads the file into folder, raises when its SHA1 doesn't match."""
        # Here, every process of every app imports cef but only python -m cef install downloads.
        import pooch

        return Path(pooch.retrieve(self.url, f'sha1:{self.sha1}', path=folder.path, progressbar=True))


class ArchiveDownload(Download):
    """A tar archive at a URL, extracted and then deleted."""

    __slots__ = ()

    def extract_into(self, folder: Folder) -> None:
        archive = self.save_into(folder)
        self.extract(archive, folder)
        archive.unlink()

    def extract(self, archive: Path, folder: Folder) -> None:
        with tarfile.open(archive) as tar:
            tar.extractall(folder.path, filter=self.member_to_extract)

    def member_to_extract(self, member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
        """The member as it's extracted, None to leave it out."""
        return tarfile.data_filter(member, path)


class BuildDownload(ArchiveDownload):
    """A build's archive, only its files and laid out the way CEF's own samples copy them next to their executable:
    Release's binaries and the resources, side by side."""

    __slots__ = ('files',)

    def __init__(self, build: Build) -> None:
        super().__init__(build.url, build.sha1)
        self.files = build.files

    def member_to_extract(self, member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
        name = self.runtime_name(member.name)
        return super().member_to_extract(member.replace(name=name), path) if name else None

    def runtime_name(self, name: str) -> str | None:
        """Where a member goes, cef_binary_<...>/Release/libcef.dll is libcef.dll, None when it isn't the build's."""
        parts = PurePosixPath(name).parts[1:]
        return '/'.join(parts[1:]) if self.is_runtime_file(parts) else None

    def is_runtime_file(self, parts: tuple[str, ...]) -> bool:
        """Whether a member's path, past cef_binary_<...>, is one of the build's files or in one of its folders."""
        return len(parts) > 1 and parts[0] in ('Release', 'Resources') and parts[1] in self.files
