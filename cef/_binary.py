# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Finds and loads CEF, next to _cef when built from source or in the user's cache after python -m cef install."""

import os
import sys

from . import _cef_binary

if sys.platform == 'win32':
    CACHE = os.path.join(os.environ['LOCALAPPDATA'], 'ceffect', 'Cache')
else:
    CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'), 'ceffect')

FOLDER = os.path.dirname(_cef_binary.__file__)
INSTALLED = os.path.join(CACHE, _cef_binary.NAME)
LIBCEF = 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'


def find() -> str | None:
    """The folder with CEF, or None if it isn't installed."""
    for folder in (FOLDER, INSTALLED):
        if os.path.isfile(os.path.join(folder, LIBCEF)):
            return folder

    return None


def load() -> None:
    """Loads an installed CEF, _cef only finds libcef on its own next to it."""
    folder = find()

    if folder is None:
        raise ImportError(f"{_cef_binary.NAME} isn't installed, run: python -m cef install")

    # ctypes takes as long to import as everything else here, so only when it's needed.
    if folder == INSTALLED:
        import ctypes

        ctypes.CDLL(os.path.join(folder, LIBCEF))
