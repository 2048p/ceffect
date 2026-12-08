# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Scrapes pages after their JavaScript ran, which plain HTTP clients can't do.
# A browser that's never shown loads each URL in turn, once it's done loading the
# frame hands back its current DOM as HTML and its text, and Python prints what it
# found as one JSON line per page.
#
#     python -m examples.03_page_scraper https://www.python.org https://en.wikipedia.org/wiki/Chromium_Embedded_Framework

import sys

from examples.shared import app_factory

from .app_browser_page_scraper import CreateBrowserProcessApp
from .app_other_page_scraper import CreateOtherProcessApp
from .app_renderer_page_scraper import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_page_scraper import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_page_scraper import main as main

    sys.exit(main(len(sys.argv), sys.argv))
