# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Saves a web page as a full-length PNG and as a PDF, from the command line.
# The browser is driven through the Chrome DevTools protocol, the same one
# Puppeteer and Playwright speak, without any DevTools window: Python sends JSON
# messages and an observer gets the answers. The viewport is emulated, so a
# phone layout is one switch away. The PDF comes from CEF's own PrintToPDF.
#
#     python -m examples.07_page_capture https://www.python.org
#     python -m examples.07_page_capture https://www.python.org --width=390 --height=844 --mobile

import sys

from examples.shared import app_factory

from .app_browser_page_capture import CreateBrowserProcessApp
from .app_other_page_capture import CreateOtherProcessApp
from .app_renderer_page_capture import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_page_capture import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_page_capture import main as main

    sys.exit(main(len(sys.argv), sys.argv))
