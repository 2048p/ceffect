# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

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
        import _winapi

        python_dll_path = _winapi.GetModuleFileName(sys.dllhandle)
        bootstrap_value = f'{python_dll_path}|{sys.executable}|{os.getcwd()}|{self.module}'

        return os.environ | {'CEFFECT_BOOTSTRAP': bootstrap_value}

    def run(self) -> int:
        arguments = [self.executable_path, '--module=ceffect', *sys.argv[1:]]
        process = subprocess.run(arguments, env=self.environment)

        return process.returncode
