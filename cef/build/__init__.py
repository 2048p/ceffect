# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""The CEF build ceffect runs on, from CEF's own builds."""

import sys

from .archive import Archive
from .build import Build
from .record import Record

if sys.platform == 'win32':
    from .build_win import WindowsBuild as PlatformBuild
else:
    from .build_linux import LinuxBuild as PlatformBuild

__all__ = ('Archive', 'Build', 'PlatformBuild', 'Record')
