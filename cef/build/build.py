# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import os
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterator
from dataclasses import dataclass

from . import _cef_binary, archive, record

# CEF goes next to _cef, like next to a C++ app's executable.
FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@dataclass(frozen=True, slots=True)
class Build:
    """A CEF binary distribution from https://cef-builds.spotifycdn.com.

    Attributes
    ----------
    name: str
        ``cef_binary_<version>_<platform>``.
    url: str
        Its minimal archive.
    sha1: str
        The archive's SHA1.
    files: tuple[str, ...]
        What a CEF app needs next to it: CEF's binaries and resources.
    strip: tuple[str, ...]
        The files that come with debug info.
    folder: str
        Where the files go.
    """

    name: str
    url: str
    sha1: str
    files: tuple[str, ...]
    strip: tuple[str, ...]
    folder: str = FOLDER

