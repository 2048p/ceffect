# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

from dataclasses import dataclass

__all__ = ('Build',)


@dataclass(frozen=True, slots=True)
class Build:
    name: str
    url: str
    sha1: str
    files: tuple[str, ...]
