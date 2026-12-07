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
        """Returns the build ceffect was made with, in the package's folder."""
        return cls(
            Build(
                _cef_binary.NAME,
                _cef_binary.URL,
                _cef_binary.SHA1,
                tuple(_cef_binary.FILES),
            ),
            PackageFolder(),
        )

    @property
    def installed(self) -> bool:
        """:class:`bool`: Whether the build is in the folder."""
        return self.folder.path_of(self.libcef).is_file()

    @property
    def files(self) -> list[Path]:
        """List[:class:`pathlib.Path`]: The build's files in the folder."""
        return self.folder.files_named(self.build.files)

    def check(self) -> None:
        """Checks the build is installed.

        Raises
        -------
        ImportError
            The build isn't installed.
        """
        if not self.installed:
            raise ImportError(
                f"{self.build.name} isn't installed, run: python -m cef install",
            )

    def install(self) -> None:
        """Downloads the build into the folder.

        Nothing goes in place until its SHA1 matched.
        """
        with tempfile.TemporaryDirectory(dir=self.folder.path) as temporary_path:
            download_folder = Folder(Path(temporary_path))

            BuildDownload(self.build).extract_into(download_folder)
            self.prepare(download_folder)
            self.folder.move_in(download_folder)

        self.record_files()

    def prepare(self, folder: Folder) -> None:
        """Called with the downloaded build before it goes in place.

        Does nothing by default.
        """

    def uninstall(self) -> None:
        """Deletes the build from the folder."""
        self.unrecord_files()

        for file_name in self.build.files:
            self.folder.delete(file_name)

    def record_files(self) -> None:
        """Lists the build's files in ceffect's RECORD.

        So uninstalling ceffect deletes them too.
        """
        package_record = Record.of(__title__)

        if not package_record:
            return

        package_record.list_paths(self.files)

    def unrecord_files(self) -> None:
        """Takes the build's files out of ceffect's RECORD."""
        package_record = Record.of(__title__)

        if not package_record:
            return

        package_record.unlist_paths(self.files)


class WindowsInstallation(Installation):
    """Represents a Windows build installed in a folder."""

    __slots__ = ()

    libcef = 'libcef.dll'


class LinuxInstallation(Installation):
    """Represents a Linux build installed in a folder."""

    __slots__ = ()

    libcef = 'libcef.so'

    def prepare(self, folder: Folder) -> None:
        """Strips libcef.so's 1.1 GB of debug info.

        The bundled build strips it too.
        """
        strip_path = shutil.which('strip')

        if not strip_path:
            return

        subprocess.run(
            [strip_path, '--strip-unneeded', folder.path_of(self.libcef)],
            check=True,
        )


if sys.platform == 'win32':
    PlatformInstallation: type[Installation] = WindowsInstallation
else:
    PlatformInstallation = LinuxInstallation
