# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Sits between the browser and the network, every request a page makes goes
# through Python first. Requests to ad and tracker hosts are canceled, the rest
# go out with a Global Privacy Control header, and HTML pages are rewritten while
# they stream in to carry a banner script. The window title counts what was
# blocked.
#
#     python -m examples.04_request_interceptor --url=https://www.theguardian.com

import sys

from examples.shared import app_factory

from .app_browser_request_interceptor import CreateBrowserProcessApp
from .app_other_request_interceptor import CreateOtherProcessApp
from .app_renderer_request_interceptor import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_request_interceptor import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_request_interceptor import main as main

    sys.exit(main(len(sys.argv), sys.argv))
