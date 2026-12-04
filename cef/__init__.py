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

from . import _binary

# python -m cef install has to run before CEF is there, so the bindings are skipped for it.
_cli_without_cef = sys.argv[0] == '-m' and _binary.find() is None

if not _cli_without_cef:
    _binary.load()
    from ._cef import *  # noqa: F403

VersionInfo = namedtuple('VersionInfo', 'major minor micro releaselevel serial')

version_info: VersionInfo = VersionInfo(major=0, minor=1, micro=0, releaselevel='final', serial=0)

del sys, namedtuple, VersionInfo
