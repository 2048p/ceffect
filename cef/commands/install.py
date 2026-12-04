# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..build import Build
from .command import Command


class Install(Command):
    __slots__ = ()

    name = 'install'
    help = 'Downloads the CEF build ceffect was made with into the package.'

    def run(self, build: Build) -> None:
        if build.installed:
            print(f'{build.name} is already in {build.folder}')
            return

        build.install()
        print(f'{build.name} is in {build.folder}')
