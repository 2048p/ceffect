# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import tarfile
from pathlib import Path, PurePosixPath

from .build import Build


class Download:
    """A build's archive, laid out the way CEF's own samples copy it next to their executable: Release's binaries and
    the resources, side by side."""

    __slots__ = ('build',)

    def __init__(self, build: Build) -> None:
        self.build = build

    def extract(self, folder: Path) -> None:
        """Downloads the archive into folder, checks its SHA1 and extracts the build's files."""
        # Here, every process of every app imports cef but only python -m cef install downloads.
        import pooch

        archive = Path(pooch.retrieve(self.build.url, f'sha1:{self.build.sha1}', path=folder, progressbar=True))

        with tarfile.open(archive) as tar:
            tar.extractall(folder, filter=self.runtime_file)

        archive.unlink()

    def runtime_file(self, member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
        """The member renamed to where it goes, None when it isn't one of the build's files."""
        _, *parts = PurePosixPath(member.name).parts

        if len(parts) > 1 and parts[0] in ('Release', 'Resources') and parts[1] in self.build.files:
            return tarfile.data_filter(member.replace(name='/'.join(parts[1:])), path)

        return None
