# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .build import PlatformInstallation
from .commands import Cli, Install, Uninstall

Cli(PlatformInstallation.current(), (Install(), Uninstall())).run()
