# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""The CEF build ceffect runs on, from CEF's own builds."""

import sys

from .build import Build
from .downloads import ArchiveDownload, BuildDownload, Download
from .folders import Folder, PackageFolder, TemporaryFolder
from .installations import Installation, LinuxInstallation, WindowsInstallation
from .record import Record

PlatformInstallation = WindowsInstallation if sys.platform == 'win32' else LinuxInstallation

__all__ = (
    'ArchiveDownload',
    'Build',
    'BuildDownload',
    'Download',
    'Folder',
    'Installation',
    'LinuxInstallation',
    'PackageFolder',
    'PlatformInstallation',
    'Record',
    'TemporaryFolder',
    'WindowsInstallation',
)
