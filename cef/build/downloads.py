# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import copy
import tarfile
from collections.abc import Iterator
from pathlib import Path

from .build import Build
from .folders import Folder

__all__ = (
    'Download',
    'ArchiveDownload',
    'BuildDownload',
)


class Download:
    """Represents a file to download, checked against its SHA1.

    Attributes
    -----------
    url: :class:`str`
        The file's URL.
    sha1: :class:`str`
        The file's SHA1.
    """

    __slots__ = ('url', 'sha1')

    def __init__(self, url: str, sha1: str) -> None:
        self.url = url
        self.sha1 = sha1

    def save_into(self, folder: Folder) -> Path:
        """Downloads the file into ``folder``, showing its progress.

        Parameters
        -----------
        folder: :class:`Folder`
            The folder it's saved in.

        Raises
        -------
        ValueError
            The file doesn't match its SHA1.

        Returns
        --------
        :class:`pathlib.Path`
            The file downloaded.
        """
        # Here, every process of every app imports cef but only python -m cef install downloads.
        import pooch

        path = pooch.retrieve(self.url, 'sha1:' + self.sha1, path=folder.path, progressbar=True)
        return Path(path)


class ArchiveDownload(Download):
    """Represents a tar archive to download, extracted and then deleted."""

    __slots__ = ()

    def extract_into(self, folder: Folder) -> None:
        """Downloads the archive into ``folder``, extracts it there and deletes it."""
        archive = self.save_into(folder)

        with tarfile.open(archive) as tar:
            # tarfile got its filters in 3.10.12 and 3.11.4, python.org's last 3.10 for Windows is 3.10.11.
            if hasattr(tarfile, 'data_filter'):
                tar.extractall(folder.path, filter=self.member_to_extract)
            else:
                tar.extractall(folder.path, self.members_to_extract(tar, folder))

        archive.unlink()

    def members_to_extract(self, tar: tarfile.TarFile, folder: Folder) -> Iterator[tarfile.TarInfo]:
        """Yields the members of ``tar`` the way :meth:`member_to_extract` returns them for ``folder``."""
        for member in tar:
            extracted = self.member_to_extract(member, str(folder.path))

            if extracted is not None:
                yield extracted

    def member_to_extract(self, member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
        """Returns ``member`` as it's extracted to ``path``, ``None`` leaves it out."""
        if hasattr(tarfile, 'data_filter'):
            return tarfile.data_filter(member, path)

        return member if member.isfile() or member.isdir() else None


class BuildDownload(ArchiveDownload):
    """Represents a build's archive to download, laid out the way CEF's own samples copy it next to their executable.

    Parameters
    -----------
    build: :class:`Build`
        The build to download.

    Attributes
    -----------
    files: Tuple[:class:`str`, ...]
        The build's files, the only ones extracted.
    """

    __slots__ = ('files',)

    def __init__(self, build: Build) -> None:
        super().__init__(build.url, build.sha1)
        self.files = build.files

    def member_to_extract(self, member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
        """Extracts the build's files from Release and Resources side by side, leaves the rest out.

        ``cef_binary_<...>/Release/libcef.dll`` is extracted as ``libcef.dll``, and
        ``cef_binary_<...>/Resources/locales/en-US.pak`` as ``locales/en-US.pak``.
        """
        parts = member.name.split('/')

        if len(parts) < 3:
            return None

        if parts[1] not in ('Release', 'Resources'):
            return None

        if parts[2] not in self.files:
            return None

        member = copy.copy(member)
        member.name = '/'.join(parts[2:])
        return super().member_to_extract(member, path)
