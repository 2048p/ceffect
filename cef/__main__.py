# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .commands import CommandParser
from .installations import PlatformInstallation

CommandParser(PlatformInstallation.in_package()).run()
