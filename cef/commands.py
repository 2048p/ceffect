# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""python -m cef's commands."""

import argparse
from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import ClassVar

from . import __version__
from .build import Installation


class Command(ABC):
    """A python -m cef command, run on an installation.

    Attributes
    ----------
    name: str
        What it's called with.
    help: str
        What it does.
    """

    __slots__ = ()

    name: ClassVar[str]
    help: ClassVar[str]

    @abstractmethod
    def run(self, installation: Installation) -> None:
        """Runs the command on installation."""

    @staticmethod
    def report(installation: Installation, state: str) -> None:
        print(f'{installation.build.name} {state} {installation.folder.path}')


class Install(Command):
    __slots__ = ()

    name = 'install'
    help = 'Downloads the CEF build ceffect was made with into the package.'

    def run(self, installation: Installation) -> None:
        if not installation.installed:
            installation.install()

        self.report(installation, 'is in')


class Uninstall(Command):
    __slots__ = ()

    name = 'uninstall'
    help = 'Removes CEF from the package, ceffect stays.'

    def run(self, installation: Installation) -> None:
        installation.uninstall()
        self.report(installation, 'was removed from')


class Cli:
    """python -m cef: its commands, run on an installation."""

    __slots__ = ('installation', 'parser')

    def __init__(self, installation: Installation, commands: Sequence[Command]) -> None:
        self.installation = installation
        self.parser = self.parser_for(installation)
        self.add_commands(commands)

    @staticmethod
    def parser_for(installation: Installation) -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(prog='python -m cef', description='Tools for helping with ceffect.')
        parser.add_argument('-V', '--version', action='version', version=f'ceffect {__version__}, {installation.build.name}')
        return parser

    def add_commands(self, commands: Sequence[Command]) -> None:
        names = self.parser.add_subparsers(required=True)

        for command in commands:
            names.add_parser(command.name, help=command.help).set_defaults(command=command)

    def run(self, arguments: Sequence[str] | None = None) -> None:
        """Runs the command arguments name, sys.argv's when None."""
        self.command_in(arguments).run(self.installation)

    def command_in(self, arguments: Sequence[str] | None) -> Command:
        return self.parser.parse_args(arguments).command
