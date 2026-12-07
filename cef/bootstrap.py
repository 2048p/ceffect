# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import _winapi
import os
import subprocess
import sys
from pathlib import Path

if sys.platform != 'win32':
    raise ImportError('cef.bootstrap only runs on Windows, where CEF has bootstrap.exe')

__all__ = ('Bootstrap',)


class Bootstrap:
    __slots__ = ('module',)

    def __init__(self, module: str) -> None:
        self.module = module

    @property
    def executable_path(self) -> Path:
        return Path(__file__).with_name('bootstrap.exe')

    @property
    def environment(self) -> dict[str, str]:
        python_dll_path = _winapi.GetModuleFileName(sys.dllhandle)

        return os.environ | {'CEFFECT_BOOTSTRAP': f'{python_dll_path}|{sys.executable}|{os.getcwd()}|{self.module}'}

    def run(self) -> int:
        return subprocess.run([self.executable_path, '--module=ceffect', *sys.argv[1:]], env=self.environment).returncode
