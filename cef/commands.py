# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import argparse
from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import ClassVar

from . import __title__, __version__
from .build import Installation

__all__ = (
    'Cli',
    'Command',
    'Install',
    'Uninstall',
)


class Command(ABC):
    """Represents a ``python -m cef`` command.

    It's called by its class's name and described by its docstring.
    """

    __slots__ = ()

    @classmethod
    def name(cls) -> str:
        """Returns what the command is called with, its lowercase name."""
        return cls.__name__.lower()

    @abstractmethod
    def run(self, installation: Installation) -> None:
        """Runs the command on ``installation``."""

    @staticmethod
    def report(installation: Installation, state: str) -> None:
        """Prints where ``installation`` is, ``state`` says how it is there."""
        print(f'{installation.build.name} {state} {installation.folder.path}')


class Install(Command):
    """Downloads the CEF build ceffect was made with into the package."""

    __slots__ = ()

    def run(self, installation: Installation) -> None:
        if not installation.installed:
            installation.install()

        self.report(installation, 'is in')


class Uninstall(Command):
    """Removes CEF from the package, ceffect stays."""

    __slots__ = ()

    def run(self, installation: Installation) -> None:
        installation.uninstall()
        self.report(installation, 'was removed from')


class Cli(argparse.ArgumentParser):
    """Tools for helping with ceffect."""

    commands: ClassVar[tuple[type[Command], ...]] = (Install, Uninstall)

    def __init__(self, installation: Installation) -> None:
        super().__init__(
            prog=f'python -m {__package__}',
            description=self.__doc__,
        )

        self.installation = installation

        self.add_argument(
            '-V',
            '--version',
            action='version',
            version=f'{__title__} {__version__}, {installation.build.name}',
        )
        self.add_commands()

    def add_commands(self) -> None:
        """Adds :attr:`commands`, each called by its name."""
        # Plain parsers for the commands, not Cli.
        names = self.add_subparsers(
            required=True,
            parser_class=argparse.ArgumentParser,
        )

        for command in self.commands:
            parser = names.add_parser(command.name(), help=command.__doc__)
            parser.set_defaults(command=command())

    def run(self, arguments: Sequence[str] | None = None) -> None:
        """Runs the command ``arguments`` names.

        :data:`sys.argv`'s when ``None``.
        """
        command: Command = self.parse_args(arguments).command
        command.run(self.installation)
