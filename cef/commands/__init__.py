# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""python -m cef's commands."""

from .cli import Cli
from .command import Command
from .install import Install
from .uninstall import Uninstall

__all__ = ('Cli', 'Command', 'Install', 'Uninstall')
