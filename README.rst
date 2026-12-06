ceffect
=======

|api| |python| |build|

.. |api| image:: https://img.shields.io/endpoint?url=https://2048p.github.io/ceffect/badges/api.json
    :target: https://2048p.github.io/ceffect/
    :alt: CEF API

.. |python| image:: https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14%20%7C%203.15-blue
    :alt: Python

.. |build| image:: https://github.com/2048p/ceffect/actions/workflows/build.yml/badge.svg
    :target: https://github.com/2048p/ceffect/actions/workflows/build.yml
    :alt: Build

The `Chromium Embedded Framework <https://github.com/chromiumembedded/cef>`_ (CEF) in Python.
The `status page <https://2048p.github.io/ceffect/>`_ shows which of CEF's methods it binds.

Key features
------------

- Same API as CEF, so the `CEF docs <https://cef-builds.spotifycdn.com/docs/stable.html>`_ apply directly.
- Fully typed.
- Sandboxed, like a C++ CEF app.
- Windows and Linux, Python 3.10 to 3.15.
- `Examples <examples>`_, including CEF's own.

Installing
----------

.. code:: sh

    pip install ceffect
    python -m cef install

The second command downloads CEF, which is too big for PyPI.

Example
-------

.. code:: py

    import sys

    import cef


    # Quits when the window is closed.
    class Client(cef.CefClient, cef.CefLifeSpanHandler):
        def __init__(self):
            cef.CefClient.__init__(self)
            cef.CefLifeSpanHandler.__init__(self)

        def GetLifeSpanHandler(self):
            return self

        def OnBeforeClose(self, browser):
            cef.CefQuitMessageLoop()


    # Opens the window once CEF is ready.
    class App(cef.CefApp, cef.CefBrowserProcessHandler):
        def __init__(self):
            cef.CefApp.__init__(self)
            cef.CefBrowserProcessHandler.__init__(self)

        def GetBrowserProcessHandler(self):
            return self

        def OnContextInitialized(self):
            window = cef.CefWindowInfo()
            settings = cef.CefBrowserSettings()
            url = 'https://www.python.org'

            cef.CefBrowserHost.CreateBrowser(window, Client(), url, settings, None, None)


    def main(main_args, sandbox_info):
        # CEF runs this script again for each of its helper processes. They stop here.
        exit_code = cef.CefExecuteProcess(main_args, None, sandbox_info)
        if exit_code >= 0:
            return exit_code

        # Start CEF.
        if not cef.CefInitialize(main_args, cef.CefSettings(), App(), sandbox_info):
            return cef.CefGetExitCode()

        # Run until the window closes, then stop CEF.
        cef.CefRunMessageLoop()
        cef.CefShutdown()
        return 0


    # On Windows, CEF's bootstrap.exe starts the script and calls RunWinMain.
    if sys.platform == 'win32':
        from cef.bootstrap import Bootstrap

        def RunWinMain(hInstance, lpCmdLine, nCmdShow, sandbox_info, version_info):
            return main(cef.CefMainArgs(hInstance), sandbox_info)

        if __name__ == '__main__':
            # 'example' is this file's name: example.py
            sys.exit(Bootstrap('example').run())
    else:
        sys.exit(main(cef.CefMainArgs(len(sys.argv), sys.argv), None))

Linux
-----

Most desktops already have what CEF needs. If not:

.. code:: sh

    # Debian, Ubuntu (libasound2t64 on Ubuntu 24.04+)
    sudo apt install ca-certificates libnss3 libatk-bridge2.0-0 libcups2 libgbm1 libxkbcommon0 libxcomposite1 libxdamage1 libxrandr2 libxfixes3 libpango-1.0-0 libcairo2 libasound2

    # Fedora
    sudo dnf install nss at-spi2-atk cups-libs mesa-libgbm libxkbcommon libXcomposite libXdamage libXrandr pango cairo alsa-lib

    # Arch
    sudo pacman -S --needed nss at-spi2-core libcups mesa libxkbcommon libxcomposite libxdamage libxrandr pango cairo alsa-lib

On Ubuntu 23.10+, if CEF stops with a ``chrome-sandbox`` error, run:

.. code:: sh

    sudo chown root:root path/to/cef/chrome-sandbox
    sudo chmod 4755 path/to/cef/chrome-sandbox

Building
--------

Needs `uv <https://docs.astral.sh/uv/>`_ and a C++ compiler (Visual Studio Build Tools on Windows, GCC on Linux).

.. code:: sh

    uv sync
    uv run python -m examples.cefsimple
