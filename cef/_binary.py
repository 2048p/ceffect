# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Finds and loads CEF, next to _cef when built from source or in the user's cache after python -m cef install."""

import ctypes
import os
import sys

import platformdirs

from . import _cef_binary

FOLDER = os.path.dirname(_cef_binary.__file__)
INSTALLED = os.path.join(platformdirs.user_cache_dir('ceffect', False), _cef_binary.NAME)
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

    if folder == INSTALLED:
        ctypes.CDLL(os.path.join(folder, LIBCEF))
