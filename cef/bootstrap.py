# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import sys
from os import environ, getcwd
from pathlib import Path
from subprocess import Popen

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
        from _winapi import GetModuleFileName
        from sys import dllhandle, executable

        return \
            environ | \
            {
                'CEFFECT_BOOTSTRAP': f'{GetModuleFileName(dllhandle)}' '|'
                                     f'{executable}' '|'
                                     f'{getcwd()}' '|'
                                     f'{self.module}'
            }

    def run(self) -> int:
        from sys import argv

        return \
            Popen(
                args=[self.executable_path, '--module=ceffect', *argv[1:]],
                env=self.environment,
            ).wait()
