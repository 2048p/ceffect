# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

from dataclasses import dataclass

from . import _cef_binary

__all__ = ('BinaryDistribution',)


@dataclass(frozen=True, slots=True)
class BinaryDistribution:
    name: str
    url: str
    sha1: str
    file_names: tuple[str, ...]

    @classmethod
    def built_with(cls) -> BinaryDistribution:
        return cls(
            _cef_binary.NAME,
            _cef_binary.URL,
            _cef_binary.SHA1,
            tuple(_cef_binary.FILE_NAMES),
        )
