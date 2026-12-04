# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import argparse
from collections.abc import Sequence
from dataclasses import dataclass

from .. import __version__
from ..build import Build
from .command import Command


@dataclass(frozen=True, slots=True)
class Cli:
    """python -m cef: its commands, run on the build ceffect was made with.

    Attributes
    ----------
    build: Build
        What the commands run on.
    commands: tuple[Command, ...]
        What it can be called with.
    """

    build: Build
    commands: tuple[Command, ...]

    def run(self, arguments: Sequence[str] | None = None) -> None:
        """Runs the command arguments name, sys.argv's when None."""
        parser = argparse.ArgumentParser(prog='python -m cef', description='Tools for helping with ceffect.')
        parser.add_argument('-V', '--version', action='version', version=f'ceffect {__version__}, {self.build.name}')

        names = parser.add_subparsers(required=True)

        for command in self.commands:
            names.add_parser(command.name, help=command.help).set_defaults(command=command)

        command: Command = parser.parse_args(arguments).command
        command.run(self.build)
