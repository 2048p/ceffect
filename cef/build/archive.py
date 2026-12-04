# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import tarfile
from collections.abc import Collection
from dataclasses import dataclass
from pathlib import Path, PurePosixPath


@dataclass(frozen=True, slots=True)
class Archive:
    """A build's archive on https://cef-builds.spotifycdn.com.

    Attributes
    ----------
    url: str
        Where it's downloaded from.
    sha1: str
        Its SHA1, checked before anything is extracted.
    """

    url: str
    sha1: str

    def extract(self, folder: Path, files: Collection[str]) -> None:
        """Downloads the archive into folder and extracts files from it, the way CEF's own samples copy them next to
        their executable: Release's binaries and the resources, side by side."""
        # Here, every process of every app imports cef but only python -m cef install downloads.
        import pooch

        archive = Path(pooch.retrieve(self.url, f'sha1:{self.sha1}', path=folder, progressbar=True))

        def runtime_file(member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
            _, *parts = PurePosixPath(member.name).parts

            if len(parts) > 1 and parts[0] in ('Release', 'Resources') and parts[1] in files:
                return tarfile.data_filter(member.replace(name='/'.join(parts[1:])), path)

            return None

        with tarfile.open(archive) as tar:
            tar.extractall(folder, filter=runtime_file)

        archive.unlink()
