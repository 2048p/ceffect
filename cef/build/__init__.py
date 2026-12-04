# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""The CEF build ceffect runs on, from CEF's own builds."""

import sys

from .build import Build
from .download import Download
from .folder import Folder
from .installation import Installation
from .record import Record

if sys.platform == 'win32':
    from .installation_win import WindowsInstallation as PlatformInstallation
else:
    from .installation_linux import LinuxInstallation as PlatformInstallation

__all__ = ('Build', 'Download', 'Folder', 'Installation', 'PlatformInstallation', 'Record')
