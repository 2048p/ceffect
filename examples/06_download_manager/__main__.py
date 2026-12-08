# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A download manager. Downloads go straight to a folder without asking, and the
# page lists them with their progress, speed and Pause, Resume, Cancel and Show
# buttons. Python starts downloads too, from any URL typed in.
#
# The page and Python talk with plain process messages this time: the renderer
# gives the page a function that sends one to the browser process, and Python
# answers by running JavaScript in the page.
#
#     python -m examples.06_download_manager --download-dir=C:\Temp

import sys

from examples.shared import app_factory

from .app_browser_download_manager import CreateBrowserProcessApp
from .app_other_download_manager import CreateOtherProcessApp
from .app_renderer_download_manager import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_download_manager import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_download_manager import main as main

    sys.exit(main(len(sys.argv), sys.argv))
