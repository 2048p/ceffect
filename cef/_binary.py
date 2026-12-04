# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""CEF's binaries. Built from source they're next to _cef, PyPI's wheels can't carry them so python -m cef install puts
them in a folder of their own, shared by every environment like Playwright's browsers. CEFFECT_CEF_PATH moves it."""

import ctypes
import json
import os
import sys
from importlib.util import find_spec
from pathlib import Path

_spec = find_spec('cef._cef')
if not (_spec and _spec.origin):
    raise ModuleNotFoundError("cef._cef isn't built", name='cef._cef')

FOLDER = Path(_spec.origin).parent
CEF_BINARY = json.loads((FOLDER / 'cef_binary.json').read_text(encoding='utf-8'))
LIBCEF = 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'

if 'CEFFECT_CEF_PATH' in os.environ:
    INSTALLED = Path(os.environ['CEFFECT_CEF_PATH'], CEF_BINARY['name'])
elif sys.platform == 'win32':
    INSTALLED = Path(os.environ['LOCALAPPDATA'], 'ceffect', CEF_BINARY['name'])
else:
    INSTALLED = Path(os.environ.get('XDG_CACHE_HOME') or Path.home() / '.cache', 'ceffect', CEF_BINARY['name'])


def load() -> bool:
    if (FOLDER / LIBCEF).is_file():
        return True

    # _cef links libcef, loaded from its own folder first it's found by its name.
    if (INSTALLED / LIBCEF).is_file():
        ctypes.CDLL(str(INSTALLED / LIBCEF))
        return True

    # While python -m looks for cef.__main__, sys.argv[0] is '-m'.
    if sys.argv[0] == '-m':
        return False

    raise ImportError(f"{CEF_BINARY['name']} isn't installed, run: python -m cef install")
