# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""CEF's binaries. Built from source they're next to _cef, PyPI's wheels can't carry them so python -m cef install puts
them in a folder of their own, shared by every environment like Playwright's browsers. CEFFECT_CEF_PATH moves it."""

import json
import os
import sys
from importlib.util import find_spec

LIBCEF = 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'


def _cef_folder() -> str:
    """_cef's folder, an editable install keeps it apart from this file."""
    spec = find_spec('cef._cef')

    if spec is None or spec.origin is None:
        raise ModuleNotFoundError("cef._cef isn't built", name='cef._cef')

    return os.path.dirname(spec.origin)


def _read_cef_binary() -> dict:
    """The CEF _cef was built with (name, url, sha1 and files), written by CMakeLists.txt."""
    with open(os.path.join(FOLDER, 'cef_binary.json'), encoding='utf-8') as file:
        return json.load(file)


def _install_folder() -> str:
    """Where python -m cef install puts it."""
    if 'CEFFECT_CEF_PATH' in os.environ:
        return os.environ['CEFFECT_CEF_PATH']

    if sys.platform == 'win32':
        return os.path.join(os.environ['LOCALAPPDATA'], 'ceffect')

    if os.environ.get('XDG_CACHE_HOME'):
        return os.path.join(os.environ['XDG_CACHE_HOME'], 'ceffect')

    return os.path.expanduser('~/.cache/ceffect')


FOLDER = _cef_folder()
CEF_BINARY = _read_cef_binary()
INSTALLED = os.path.join(_install_folder(), CEF_BINARY['name'])


def load() -> None:
    """_cef links libcef by its name, it's only found on its own next to it."""
    folder = find()

    if folder is None:
        raise ImportError(f"{CEF_BINARY['name']} isn't installed, run: python -m cef install")

    if folder == INSTALLED:
        _load_installed()


def find() -> str | None:
    """The folder CEF is in: next to _cef when built from source, else the one python -m cef install puts it in."""
    if _has_libcef(FOLDER):
        return FOLDER

    if _has_libcef(INSTALLED):
        return INSTALLED

    return None


def _has_libcef(folder: str) -> bool:
    return os.path.isfile(os.path.join(folder, LIBCEF))


def _load_installed() -> None:
    # Only imported here, it's slow and every process CEF launches runs this.
    import ctypes

    ctypes.CDLL(os.path.join(INSTALLED, LIBCEF))
