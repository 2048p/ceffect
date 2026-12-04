# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys

# Entry point function shared by executable targets.
if sys.platform == 'win32':
    from examples.shared.main_win import wWinMain as wWinMain
else:
    from examples.shared.main_linux import main as main
