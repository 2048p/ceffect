# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import sys
from os import environ, getcwd
from pathlib import Path
from subprocess import Popen

if sys.platform != 'win32':
    raise ImportError('cef.bootstrap only runs on Windows, where CEF has bootstrap.exe')

from _winapi import GetModuleFileName
from sys import argv, dllhandle, executable

__all__ = ('Bootstrap',)


class Bootstrap(Popen[bytes]):
    def __init__(self, module: str) -> None:
        self.module = module

        super().__init__(
            args=[self._executable_path(), '--module=ceffect', *argv[1:]],
            env=self._environment(),
        )

    def _executable_path(self) -> Path:
        return Path(__file__).with_name('bootstrap.exe')

    def _environment(self) -> dict[str, str]:
        return \
            environ | \
            {
                'CEFFECT_BOOTSTRAP': f'{GetModuleFileName(dllhandle)}' '|'
                                     f'{executable}' '|'
                                     f'{getcwd()}' '|'
                                     f'{self.module}'
            }
