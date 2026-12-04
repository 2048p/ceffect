# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..build import Build
from .command import Command


class Uninstall(Command):
    __slots__ = ()

    name = 'uninstall'
    help = 'Removes CEF from the package, ceffect stays.'

    def run(self, build: Build) -> None:
        build.uninstall()
        print(f'{build.name} was removed from {build.folder}')
