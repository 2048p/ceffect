# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A desktop widget: a clock and a to-do list floating over the desktop, with
# rounded corners and a soft shadow over whatever is behind it.
#
# There is no browser window. The browser renders offscreen and hands Python
# its pixels, Python puts them on a transparent window (Win32 or X11) and
# sends the browser every mouse and keyboard event that window gets.
#
# Drag it by the clock, close it with the x or Alt+F4. The pin keeps it above
# other windows.
#
#     python -m examples.09_desktop_widget

import sys

from examples.shared import app_factory

from .app_browser_desktop_widget import CreateBrowserProcessApp
from .app_other_desktop_widget import CreateOtherProcessApp
from .app_renderer_desktop_widget import CreateRendererProcessApp

app_factory.CreateBrowserProcessApp = CreateBrowserProcessApp
app_factory.CreateRendererProcessApp = CreateRendererProcessApp
app_factory.CreateOtherProcessApp = CreateOtherProcessApp

if sys.platform == 'win32':
    from cef.bootstrap import Bootstrap

    # Built with the sandbox, bootstrap.exe calls it in every process.
    from .main_desktop_widget import RunWinMain as RunWinMain

    if __name__ == '__main__':
        sys.exit(Bootstrap(f'{__package__}.__main__').wait())
else:
    from .main_desktop_widget import main as main

    sys.exit(main(len(sys.argv), sys.argv))
