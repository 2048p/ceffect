# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Port of CEF's tests/cefsimple. This file is its CMakeLists.txt: it picks the
# sources the executable is built from and runs it.
#
#     python -m examples.cefsimple [--url=...] [--use-native] [--use-alloy-style]

import sys

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .cefsimple_win import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .cefsimple_linux import main as main

    sys.exit(main(len(sys.argv), sys.argv))
