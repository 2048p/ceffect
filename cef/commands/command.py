# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from abc import ABC, abstractmethod
from typing import ClassVar

from ..build import Build


class Command(ABC):
    """A python -m cef command, run on a build.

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
    def run(self, build: Build) -> None:
        """Runs the command on build."""
