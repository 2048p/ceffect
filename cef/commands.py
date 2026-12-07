# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from __future__ import annotations

import argparse
from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import ClassVar

from . import __title__, __version__
from .installations import Installation

__all__ = (
    'Command',
    'CommandParser',
    'Install',
    'Uninstall',
)


class Command(ABC):
    __slots__ = ()

    @classmethod
    def name(cls) -> str:
        return cls.__name__.lower()

    @abstractmethod
    def run(self, installation: Installation) -> None:
        pass

    @staticmethod
    def print_state(installation: Installation, state: str) -> None:
        print(f'{installation.distribution.name} {state} {installation.folder.path}')


class Install(Command):
    """Downloads the CEF build ceffect was made with into the package."""

    __slots__ = ()

    def run(self, installation: Installation) -> None:
        if not installation.is_installed:
            installation.install()

        self.print_state(installation, 'is in')


class Uninstall(Command):
    """Removes CEF from the package, ceffect stays."""

    __slots__ = ()

    def run(self, installation: Installation) -> None:
        installation.uninstall()
        self.print_state(installation, 'was removed from')


class CommandParser(argparse.ArgumentParser):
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
            version=f'{__title__} {__version__}, {installation.distribution.name}',
        )
        self.add_command_parsers()

    def add_command_parsers(self) -> None:
        subparsers = self.add_subparsers(required=True, parser_class=argparse.ArgumentParser)

        for command_class in self.commands:
            subparsers.add_parser(
                command_class.name(),
                help=command_class.__doc__,
            ).set_defaults(command=command_class())

    def run(self, arguments: Sequence[str] | None = None) -> None:
        self.parse_args(arguments).command.run(self.installation)
