# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Gives pages a window.native object implemented in Python, right in the renderer
# process that runs their JavaScript. No messages to the browser process: calls
# are synchronous, exceptions are thrown into JavaScript, ArrayBuffers are shared
# with Python without a copy, and slow work runs on a Python thread behind a
# Promise while the page stays responsive.
#
#     python -m examples.05_javascript_api

import sys

from examples.shared import app_factory

from .app_browser_javascript_api import CreateBrowserProcessApp
from .app_other_javascript_api import CreateOtherProcessApp
from .app_renderer_javascript_api import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_javascript_api import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_javascript_api import main as main

    sys.exit(main(len(sys.argv), sys.argv))
