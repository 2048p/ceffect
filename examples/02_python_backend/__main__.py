# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A small file browser whose page calls Python functions and gets their results
# back, the way an Electron app talks to Node. Pages talk to the browser process
# through CEF's message router (window.cefQuery), each call is a JSON request
# that runs on a worker thread so CEF's UI thread never waits for Python.
# A persistent query lets Python push to the page too, here a clock.
#
#     python -m examples.02_python_backend

import sys

from examples.shared import app_factory

from .app_browser_python_backend import CreateBrowserProcessApp
from .app_other_python_backend import CreateOtherProcessApp
from .app_renderer_python_backend import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_python_backend import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_python_backend import main as main

    sys.exit(main(len(sys.argv), sys.argv))
