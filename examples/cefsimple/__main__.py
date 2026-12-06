# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Port of CEF's tests/cefsimple. This file is its CMakeLists.txt: it picks the
# sources the executable is built from and runs it.
#
#     python -m examples.cefsimple [--url=...] [--use-native] [--use-alloy-style]

import sys

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox: a DLL bootstrap.exe runs.
    sys.exit(Bootstrap(f'{__package__}.cefsimple_win').run())
else:
    from .cefsimple_linux import main

    sys.exit(main(len(sys.argv), sys.argv))
