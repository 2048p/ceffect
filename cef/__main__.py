# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import argparse

from . import __title__, __version__
from .binary import Binary


class Cli(argparse.ArgumentParser):
    def __init__(self, binary: Binary) -> None:
        super().__init__(prog='python -m cef', description='Tools for helping with ceffect.')

        self.binary = binary

        self.add_argument(
            '-V', '--version', action='version', version=f'{__title__} {__version__}, {binary.distribution.name}'
        )

        commands = self.add_subparsers(required=True, parser_class=argparse.ArgumentParser)

        for command in (self.install, self.uninstall):
            commands.add_parser(command.__name__, help=command.__doc__).set_defaults(command=command)

    def run(self) -> None:
        self.parse_args().command()

    def install(self) -> None:
        """Downloads the CEF build ceffect was made with into the package."""

        if not self.binary.is_downloaded:
            self.binary.download()

        self.print_binary_state('is in')

    def uninstall(self) -> None:
        """Removes CEF from the package, ceffect stays."""

        self.binary.delete()
        self.print_binary_state('was removed from')

    def print_binary_state(self, state: str) -> None:
        print(f'{self.binary.distribution.name} {state} {self.binary.package.path}')


Cli(Binary.for_this_platform()).run()
