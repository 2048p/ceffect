# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A browser inside a tkinter app: tkinter draws the toolbar and status bar, CEF
# draws the page into a tkinter frame as a child window.
#
# Each runs its own message loop on its own thread. tkinter keeps the main
# thread, CEF gets a UI thread of its own (multi_threaded_message_loop). CEF's
# callbacks queue what tkinter has to show and tkinter runs it, browser calls
# from tkinter are posted to CEF's UI thread. Neither thread ever waits on the
# other.
#
#     python -m examples.08_tkinter_browser

import sys

from examples.shared import app_factory

from .app_browser_tkinter_browser import CreateBrowserProcessApp
from .app_other_tkinter_browser import CreateOtherProcessApp
from .app_renderer_tkinter_browser import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_tkinter_browser import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_tkinter_browser import main as main

    sys.exit(main(len(sys.argv), sys.argv))
