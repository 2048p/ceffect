# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A desktop window whose whole UI is one HTML file. The smallest app you can
# build on CEF: one client, one Views window, one data: URI.
#
#     python -m examples.01_html_window

import sys

from examples.shared import app_factory

from .app_browser_html_window import CreateBrowserProcessApp
from .app_other_html_window import CreateOtherProcessApp
from .app_renderer_html_window import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_html_window import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_html_window import main as main

    sys.exit(main(len(sys.argv), sys.argv))
