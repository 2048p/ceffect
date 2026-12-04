# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""CEF's binaries. Built from source they're next to _cef, PyPI's wheels can't carry them so python -m cef install puts
them in a folder of their own, shared by every environment like Playwright's browsers. CEFFECT_CEF_PATH moves it.

Every process CEF launches imports this, json and ctypes are only imported when CEF isn't next to _cef."""

from __future__ import annotations

import os
import sys
from importlib.util import find_spec

# typing takes longer to import than everything else here.
TYPE_CHECKING = False

if TYPE_CHECKING:
    from typing import TypedDict

    class CefBinary(TypedDict):
        name: str
        url: str
        sha1: str
        files: list[str]


_spec = find_spec('cef._cef')
if not (_spec and _spec.origin):
    raise ModuleNotFoundError("cef._cef isn't built", name='cef._cef')

# _cef's folder, an editable install keeps it apart from this one.
_basedir = os.path.dirname(_spec.origin)
_filename = 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'


class CefNotInstalled(ImportError):
    """Raised by import cef when CEF is neither next to _cef nor installed with python -m cef install."""


def cef_binary() -> CefBinary:
    """The CEF _cef was built with, as CMakeLists.txt wrote it in cef_binary.json."""
    import json

    with open(os.path.join(_basedir, 'cef_binary.json'), encoding='utf-8') as file:
        return json.load(file)


def bundled_path() -> str:
    """libcef next to _cef, where a package built from source has it."""
    return os.path.join(_basedir, _filename)


def installed_path() -> str:
    """The folder python -m cef install puts CEF in."""
    if 'CEFFECT_CEF_PATH' in os.environ:
        base = os.environ['CEFFECT_CEF_PATH']
    elif sys.platform == 'win32':
        base = os.path.join(os.environ['LOCALAPPDATA'], 'ceffect')
    else:
        base = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'), 'ceffect')

    return os.path.join(base, cef_binary()['name'])


def load_default() -> bool:
    """Gets libcef ready for _cef, which links it by its name. False only while python -m cef looks for cef.__main__
    without CEF, installing it is what that's for."""
    if os.path.isfile(bundled_path()):
        return True

    # Loaded from its own folder first, _cef finds it by its name.
    installed = os.path.join(installed_path(), _filename)

    if os.path.isfile(installed):
        import ctypes

        ctypes.CDLL(installed)
        return True

    if sys.argv[0] == '-m':
        return False

    raise CefNotInstalled(f"{cef_binary()['name']} isn't installed, run: python -m cef install")
