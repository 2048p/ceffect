# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

from argparse import ArgumentParser

from . import __title__, __version__
from .binary import Binary


class Cli(ArgumentParser):
    def __init__(self, binary: Binary) -> None:
        super().__init__(prog='python -m cef', description='Tools for helping with ceffect.')

        self.binary = binary

        self.add_argument(
            '-V', '--version',
            action='version',
            version=f'{__title__} {__version__}, {binary.name}',
        )

        commands = self.add_subparsers(required=True, parser_class=ArgumentParser)

        commands \
            .add_parser('install', help='Downloads CEF into the package.') \
            .set_defaults(command=self.install)

        commands \
            .add_parser('uninstall', help='Removes CEF from the package.') \
            .set_defaults(command=self.uninstall)

    def run(self) -> None:
        self.parse_args().command()

    def install(self) -> None:
        if not self.binary.is_downloaded:
            self.binary.download()

        print(f'{self.binary.name} is in {self.binary.path}')

    def uninstall(self) -> None:
        self.binary.delete()

        print(f'{self.binary.name} was removed from {self.binary.path}')


Cli(Binary.for_this_platform()).run()
