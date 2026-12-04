# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Build:
    """A CEF binary distribution from https://cef-builds.spotifycdn.com.

    Attributes
    ----------
    name: str
        ``cef_binary_<version>_<platform>``.
    url: str
        Its minimal archive.
    sha1: str
        The archive's SHA1.
    files: tuple[str, ...]
        What a CEF app needs next to it, CEF's binaries and resources as CEF's CMake lists them.
    """

    name: str
    url: str
    sha1: str
    files: tuple[str, ...]
