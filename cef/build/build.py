# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import shutil
import tempfile
from abc import ABC, abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar

from . import _cef_binary
from .archive import Archive
from .record import Record

# Next to _cef, which _cef_binary.py is installed with. An editable install runs this file from the repository.
FOLDER = Path(_cef_binary.__file__).absolute().parent.parent

BuildT = TypeVar('BuildT', bound='Build')


@dataclass(frozen=True, slots=True)
class Build(ABC):
    """A CEF binary distribution: the files a CEF app needs next to it.

    Attributes
    ----------
    name: str
        ``cef_binary_<version>_<platform>``.
    archive: Archive
        Where it's downloaded from.
    files: tuple[str, ...]
        CEF's binaries and resources, as CEF's CMake lists them.
    folder: Path
        Where they go, like next to a C++ app's executable.
    """

    name: str
    url: str
    sha1: str
    files: tuple[str, ...]
    strip: tuple[str, ...]
    folder: str = FOLDER

    @classmethod
    def current(cls) -> 'Build':
        """The build ceffect was made with."""
        return cls(
            _cef_binary.NAME,
            _cef_binary.URL,
            _cef_binary.SHA1,
            tuple(_cef_binary.FILES),
            tuple(_cef_binary.STRIP),
        )

    @property
    def installed(self) -> bool:
        return os.path.isfile(os.path.join(self.folder, 'libcef.dll' if sys.platform == 'win32' else 'libcef.so'))

    def check(self) -> None:
        """Raises :exc:`ImportError` when the build isn't installed."""
        if not self.installed:
            raise ImportError(f"{self.name} isn't installed, run: python -m cef install")

    def install(self) -> None:
        """Downloads the build into :attr:`folder`, nothing goes in place until its SHA1 matched."""
        with tempfile.TemporaryDirectory(dir=self.folder) as folder:
            archive.extract(self, folder)

            # Linux's libcef.so comes with 1.1 GB of debug info, the bundled build strips it too.
            if strip := shutil.which('strip'):
                for name in self.strip:
                    subprocess.run([strip, '--strip-unneeded', os.path.join(folder, name)], check=True)

            for name in os.listdir(folder):
                remove(os.path.join(self.folder, name))
                os.replace(os.path.join(folder, name), os.path.join(self.folder, name))

        record.add(self.paths())

    def uninstall(self) -> None:
        """Removes the build from :attr:`folder`."""
        record.remove(self.paths())

        for name in self.files:
            remove(os.path.join(self.folder, name))

    def paths(self) -> Iterator[str]:
        """The build's files in :attr:`folder`."""
        for name in self.files:
            path = os.path.join(self.folder, name)

            if os.path.isfile(path):
                yield path

            for root, _, children in os.walk(path):
                yield from (os.path.join(root, child) for child in children)


def remove(path: str) -> None:
    if os.path.isdir(path):
        shutil.rmtree(path)
    elif os.path.exists(path):
        os.remove(path)
