"""
CEF bindings for Python
~~~~~~~~~~~~~~~~~~~~~~~

Bindings for the Chromium Embedded Framework (CEF)

:copyright: (c) 2026-present 2048p
:license: MIT, see LICENSE for more details.

"""

__title__ = 'ceffect'
__author__ = '2048p'
__license__ = 'MIT'
__copyright__ = 'Copyright 2026-present 2048p'
__version__ = '0.1.0'

import sys
from collections import namedtuple

from . import build

# python -m cef installs and removes CEF, it doesn't load it.
if sys.argv[0] != '-m':
    build.PlatformInstallation.current().check()
    from ._cef import *  # noqa: F403

VersionInfo = namedtuple('VersionInfo', 'major minor micro releaselevel serial')

version_info: VersionInfo = VersionInfo(major=0, minor=1, micro=0, releaselevel='final', serial=0)

del sys, namedtuple, VersionInfo
