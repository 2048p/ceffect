# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import shutil
import subprocess
from pathlib import Path

from .build import Build


class LinuxBuild(Build):
    """A Linux build, ``linux64``."""

    __slots__ = ()

    @property
    def libcef(self) -> str:
        return 'libcef.so'

    def prepare(self, folder: Path) -> None:
        # libcef.so comes with 1.1 GB of debug info, the bundled build strips it too.
        if strip := shutil.which('strip'):
            subprocess.run([strip, '--strip-unneeded', folder / self.libcef], check=True)
