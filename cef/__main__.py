# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import argparse

from . import __title__, __version__
from .installer import Installer


class Cli(argparse.ArgumentParser):
    def __init__(self, installer: Installer) -> None:
        super().__init__(prog='python -m cef', description='Tools for helping with ceffect.')

        self.installer = installer

        self.add_argument(
            '-V',
            '--version',
            action='version',
            version=f'{__title__} {__version__}, {installer.distribution.name}',
        )

        commands = self.add_subparsers(required=True, parser_class=argparse.ArgumentParser)

        commands.add_parser(
            'install',
            help='Downloads the CEF build ceffect was made with into the package.',
        ).set_defaults(command=self.install)

        commands.add_parser(
            'uninstall',
            help='Removes CEF from the package, ceffect stays.',
        ).set_defaults(command=self.uninstall)

    def run(self) -> None:
        self.parse_args().command()

    def install(self) -> None:
        if not self.installer.is_installed:
            self.installer.install()

        self.print_state('is in')

    def uninstall(self) -> None:
        self.installer.uninstall()
        self.print_state('was removed from')

    def print_state(self, state: str) -> None:
        print(f'{self.installer.distribution.name} {state} {self.installer.package.path}')


Cli(Installer.for_this_platform()).run()
