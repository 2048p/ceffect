# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import os
import tarfile
from typing import TYPE_CHECKING

import pooch

if TYPE_CHECKING:
    from .build import Build


def extract(build: 'Build', folder: str) -> None:
    """Downloads the build's archive into folder, checks its SHA1 and extracts what a CEF app needs."""
    path = pooch.retrieve(build.url, f'sha1:{build.sha1}', path=folder, progressbar=True)

    # What CEF's own samples copy next to their executable: Release's binaries and the resources.
    def runtime_files(member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
        parts = member.name.split('/')[1:]

        if len(parts) > 1 and parts[0] in ('Release', 'Resources') and parts[1] in build.files:
            return tarfile.data_filter(member.replace(name='/'.join(parts[1:])), path)

        return None

    with tarfile.open(path) as tar:
        tar.extractall(folder, filter=runtime_files)

    os.remove(path)
