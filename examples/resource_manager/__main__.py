# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Port of cef-project's examples/resource_manager. This file is its
# CMakeLists.txt: it picks the sources the executable is built from and runs it.
#
#     python -m examples.resource_manager

import sys

from examples.minimal.app_other_minimal import CreateOtherProcessApp
from examples.minimal.app_renderer_minimal import CreateRendererProcessApp
from examples.shared import app_factory

from .app_browser_impl import CreateBrowserProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from examples.minimal.main_minimal import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from examples.minimal.main_minimal import main as main

    sys.exit(main(len(sys.argv), sys.argv))
