# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import ctypes
import os
import subprocess
import sys
from pathlib import Path

from .build import PackageFolder

__all__ = ('Bootstrap',)


class Bootstrap:
    """Represents CEF's bootstrap.exe, the executable Windows' sandbox needs.

    A C++ app built with the sandbox is a DLL bootstrap.exe runs, it calls
    the DLL's ``RunWinMain`` in every process of the app. Here bootstrap.exe
    runs ceffect.dll, which calls :attr:`module`'s ``RunWinMain``.

    Attributes
    -----------
    module: :class:`str`
        The name of the module with ``RunWinMain``, imported like
        ``python -m`` imports it.
    """

    __slots__ = ('module',)

    def __init__(self, module: str) -> None:
        self.module = module

    @property
    def executable(self) -> Path:
        """:class:`Path`: bootstrap.exe, next to CEF."""
        return PackageFolder().path_of('bootstrap.exe')

    @staticmethod
    def python_dll() -> str:
        """Returns the path of this Python's DLL, ceffect.dll runs it."""
        dll_path = ctypes.create_unicode_buffer(32768)

        ctypes.windll.kernel32.GetModuleFileNameW(
            ctypes.c_void_p(sys.dllhandle),
            dll_path,
            len(dll_path),
        )
        return dll_path.value

    def environment(self) -> dict[str, str]:
        """Returns this process's environment, with what ceffect.dll runs.

        ``CEFFECT_BOOTSTRAP`` holds the Python DLL, executable, working
        directory and module, separated by ``|``.
        """
        return os.environ | {
            'CEFFECT_BOOTSTRAP': f'{self.python_dll()}|{sys.executable}|{os.getcwd()}|{self.module}',
        }

    def run(self) -> int:
        """Runs the app through bootstrap.exe.

        It gets this process's arguments and standard streams.

        Returns
        --------
        :class:`int`
            The app's exit code.
        """
        return subprocess.run(
            [self.executable, '--module=ceffect', *sys.argv[1:]],
            env=self.environment(),
        ).returncode
