# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

from dataclasses import dataclass

__all__ = ('Build',)


@dataclass(frozen=True, slots=True)
class Build:
    """Represents a CEF binary distribution.

    From https://cef-builds.spotifycdn.com.

    Attributes
    -----------
    name: :class:`str`
        The distribution's name, ``cef_binary_<version>_<platform>``.
    url: :class:`str`
        The URL of its minimal archive.
    sha1: :class:`str`
        The SHA1 of its archive.
    files: Tuple[:class:`str`, ...]
        The files a CEF app needs next to it, CEF's binaries and
        resources as CEF's CMake lists them.
    """

    name: str
    url: str
    sha1: str
    files: tuple[str, ...]
