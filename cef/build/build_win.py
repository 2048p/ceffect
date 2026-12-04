# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .build import Build


class WindowsBuild(Build):
    """A Windows build, ``windows64`` or ``windows32``."""

    __slots__ = ()

    @property
    def libcef(self) -> str:
        return 'libcef.dll'
