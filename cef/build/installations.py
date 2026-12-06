# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import ClassVar

from .. import __title__
from . import _cef_binary
from .build import Build
from .downloads import BuildDownload
from .folders import Folder, PackageFolder
from .record import Record

__all__ = (
    'Installation',
    'LinuxInstallation',
    'PlatformInstallation',
    'WindowsInstallation',
)


class Installation:
    """Represents a build installed in a folder.

    Attributes
    -----------
    libcef: :class:`str`
        The name of libcef's file, set by each platform's subclass.
    build: :class:`Build`
        The build.
    folder: :class:`Folder`
        The folder it's installed in.
    """

    __slots__ = ('build', 'folder')

    libcef: ClassVar[str]

    def __init__(self, build: Build, folder: Folder) -> None:
        self.build = build
        self.folder = folder

    @classmethod
    def current(cls) -> Installation:
        """Returns the build ceffect was made with, in the ``cef`` package's folder."""
        build = Build(_cef_binary.NAME, _cef_binary.URL, _cef_binary.SHA1, tuple(_cef_binary.FILES))
        return cls(build, PackageFolder())

    @property
    def installed(self) -> bool:
        """:class:`bool`: Whether the build is in the folder."""
        return self.folder.path_of(self.libcef).is_file()

    def check(self) -> None:
        """Checks the build is installed.

        Raises
        -------
        ImportError
            The build isn't installed.
        """
        if not self.installed:
            raise ImportError(f"{self.build.name} isn't installed, run: python -m cef install")

    def install(self) -> None:
        """Downloads the build into the folder, nothing goes in place until its SHA1 matched."""
        # Made in the folder itself, so moving the files in is a rename.
        with tempfile.TemporaryDirectory(dir=self.folder.path) as temporary:
            downloaded = Folder(Path(temporary))
            BuildDownload(self.build).extract_into(downloaded)
            self.prepare(downloaded)
            self.folder.move_in(downloaded)

        self.record_files()

    def prepare(self, folder: Folder) -> None:
        """Called with the downloaded build before it goes in place, does nothing by default."""

    def uninstall(self) -> None:
        """Deletes the build from the folder."""
        self.unrecord_files()

        for name in self.build.files:
            self.folder.delete(name)

    def record_files(self) -> None:
        """Lists the build's files in ceffect's RECORD, so uninstalling ceffect deletes them too."""
        record = Record.of(__title__)

        if record is not None:
            record.list_paths(self.folder.files_named(self.build.files))

    def unrecord_files(self) -> None:
        """Takes the build's files out of ceffect's RECORD."""
        record = Record.of(__title__)

        if record is not None:
            record.unlist_paths(self.folder.files_named(self.build.files))


class WindowsInstallation(Installation):
    """Represents a Windows build installed in a folder."""

    __slots__ = ()

    libcef = 'libcef.dll'


class LinuxInstallation(Installation):
    """Represents a Linux build installed in a folder."""

    __slots__ = ()

    libcef = 'libcef.so'

    def prepare(self, folder: Folder) -> None:
        """Strips libcef.so's 1.1 GB of debug info, the bundled build strips it too."""
        if strip := shutil.which('strip'):
            subprocess.run([strip, '--strip-unneeded', folder.path_of(self.libcef)], check=True)


PlatformInstallation: type[Installation] = WindowsInstallation if sys.platform == 'win32' else LinuxInstallation
