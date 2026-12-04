# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .installation import Installation


class WindowsInstallation(Installation):
    __slots__ = ()

    @property
    def libcef(self) -> str:
        return 'libcef.dll'
