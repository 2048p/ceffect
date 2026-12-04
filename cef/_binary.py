# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""CEF's binaries. Built from source they're next to _cef, PyPI's wheels can't carry them so python -m cef install puts
them in a folder of their own, shared by every environment like Playwright's browsers. CEFFECT_CEF_PATH moves it."""

import json
import os
import sys
from importlib.util import find_spec

_spec = find_spec('cef._cef')
if _spec is None or _spec.origin is None:
    raise ModuleNotFoundError("cef._cef isn't built", name='cef._cef')

# _cef's folder, an editable install keeps it apart from this file.
FOLDER = os.path.dirname(_spec.origin)
LIBCEF = 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'

# The CEF _cef was built with (name, url, sha1 and files), written by CMakeLists.txt.
with open(os.path.join(FOLDER, 'cef_binary.json'), encoding='utf-8') as file:
    CEF_BINARY = json.load(file)

# Where python -m cef install puts it.
if 'CEFFECT_CEF_PATH' in os.environ:
    _folder = os.environ['CEFFECT_CEF_PATH']

elif sys.platform == 'win32':
    _folder = os.path.join(os.environ['LOCALAPPDATA'], 'ceffect')

else:
    _folder = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'), 'ceffect')

INSTALLED = os.path.join(_folder, CEF_BINARY['name'])


def is_bundled() -> bool:
    return os.path.isfile(os.path.join(FOLDER, LIBCEF))


def is_installed() -> bool:
    return os.path.isfile(os.path.join(INSTALLED, LIBCEF))


def load() -> None:
    """_cef links libcef by its name. Next to it, it's found on its own, an installed one is loaded first."""
    if is_bundled():
        return

    if not is_installed():
        raise ImportError(f"{CEF_BINARY['name']} isn't installed, run: python -m cef install")

    # Only imported here, it's slow and every process CEF launches runs this.
    import ctypes

    ctypes.CDLL(os.path.join(INSTALLED, LIBCEF))
