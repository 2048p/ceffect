# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import ctypes
import os
import subprocess
import sys
from pathlib import Path

from .folders import PackageFolder

if sys.platform != 'win32':
    raise ImportError('cef.bootstrap only runs on Windows, where CEF has bootstrap.exe')

__all__ = ('Bootstrap',)


class Bootstrap:
    __slots__ = ('module',)

    def __init__(self, module: str) -> None:
        self.module = module

    @property
    def executable(self) -> Path:
        return PackageFolder().path_of('bootstrap.exe')

    @staticmethod
    def python_dll() -> str:
        dll_path = ctypes.create_unicode_buffer(32768)

        ctypes.windll.kernel32.GetModuleFileNameW(
            ctypes.c_void_p(sys.dllhandle),
            dll_path,
            len(dll_path),
        )

        return dll_path.value

    def environment(self) -> dict[str, str]:
        return os.environ | {
            'CEFFECT_BOOTSTRAP': f'{self.python_dll()}|{sys.executable}|{os.getcwd()}|{self.module}',
        }

    def run(self) -> int:
        return subprocess.run(
            [self.executable, '--module=ceffect', *sys.argv[1:]],
            env=self.environment(),
        ).returncode
