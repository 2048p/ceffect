# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import os
import sys

from . import _cef_binary

# CEF sits next to _cef, put there by the build or by python -m cef install.
FOLDER = os.path.dirname(os.path.abspath(_cef_binary.__file__))
LIBCEF = 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'


def installed() -> bool:
    return os.path.isfile(os.path.join(FOLDER, LIBCEF))


def check() -> None:
    if not installed():
        raise ImportError(f"{_cef_binary.NAME} isn't installed, run: python -m cef install")
