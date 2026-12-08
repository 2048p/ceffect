# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .binary import Archive, Binary, Download


def main() -> None:
    binary = Binary()

    if binary.is_downloaded:
        return

    with (
        Download() as archive_path,
        Archive.open(archive_path) as archive,
    ):
        binary.install_runtime_files(archive)


main()
