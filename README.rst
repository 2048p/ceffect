ceffect
=======

Bindings for the `Chromium Embedded Framework <https://github.com/chromiumembedded/cef>`_ (CEF) in Python.
Installed as ``ceffect``, imported as ``cef``.

The API is a 1 to 1 translation of CEF: same names, same signatures and the same documentation,
so the `CEF docs <https://cef-builds.spotifycdn.com/docs/stable.html>`_ apply directly.

Installing
----------

.. code:: sh

    pip install ceffect
    python -m cef install

.. note::

    CEF is too big for PyPI. ``python -m cef install`` downloads it into the package, ``python -m cef uninstall``
    removes it.

Example
-------

A window with a page in it, saved as ``example.py``:

.. code:: py

    import sys

    import cef


    class Client(cef.CefClient, cef.CefLifeSpanHandler):
        def __init__(self):
            cef.CefClient.__init__(self)
            cef.CefLifeSpanHandler.__init__(self)

        def GetLifeSpanHandler(self):
            return self

        def OnBeforeClose(self, browser):
            cef.CefQuitMessageLoop()


    class App(cef.CefApp, cef.CefBrowserProcessHandler):
        def __init__(self):
            cef.CefApp.__init__(self)
            cef.CefBrowserProcessHandler.__init__(self)

        def GetBrowserProcessHandler(self):
            return self

        def OnContextInitialized(self):
            cef.CefBrowserHost.CreateBrowser(
                cef.CefWindowInfo(), Client(), 'https://www.python.org', cef.CefBrowserSettings(), None, None
            )


    def main(main_args, sandbox_info):
        exit_code = cef.CefExecuteProcess(main_args, None, sandbox_info)
        if exit_code >= 0:
            return exit_code

        if not cef.CefInitialize(main_args, cef.CefSettings(), App(), sandbox_info):
            return cef.CefGetExitCode()

        cef.CefRunMessageLoop()
        cef.CefShutdown()
        return 0


    if sys.platform == 'win32':
        from cef.bootstrap import Bootstrap

        def RunWinMain(hInstance, lpCmdLine, nCmdShow, sandbox_info, version_info):
            return main(cef.CefMainArgs(hInstance), sandbox_info)

        if __name__ == '__main__':
            sys.exit(Bootstrap('example').run())
    else:
        sys.exit(main(cef.CefMainArgs(len(sys.argv), sys.argv), None))

.. code:: sh

    python example.py

.. note::

    Like a C++ CEF app, every process (renderer, GPU...) runs the script again, ``CefExecuteProcess`` is where
    those end. On Windows the sandbox needs CEF's ``bootstrap.exe`` as the executable: ``Bootstrap('example')`` runs
    it, and it calls ``RunWinMain`` of the module with that name (the file's) in every process.

.. tip::

    `examples/ <examples>`_ has CEF's own examples ported file by file, starting with
    `cefsimple <examples/cefsimple>`_.

Linux
-----

x64 with X11 (Wayland desktops run it through XWayland). CEF needs a few of the desktop's libraries, most
desktops already have them:

.. code:: sh

    # Debian, Ubuntu, Pop!_OS, Mint (libasound2t64 instead of libasound2 since Ubuntu 24.04)
    sudo apt install ca-certificates libnss3 libatk-bridge2.0-0 libcups2 libgbm1 libxkbcommon0 libxcomposite1 libxdamage1 libxrandr2 libxfixes3 libpango-1.0-0 libcairo2 libasound2
    # Fedora, RHEL, Rocky, Alma
    sudo dnf install nss at-spi2-atk cups-libs mesa-libgbm libxkbcommon libXcomposite libXdamage libXrandr pango cairo alsa-lib
    # Arch, Manjaro
    sudo pacman -S --needed nss at-spi2-core libcups mesa libxkbcommon libxcomposite libxdamage libxrandr pango cairo alsa-lib

.. note::

    Ubuntu 23.10 and later only let apps with an AppArmor profile use Chromium's sandbox. Without one CEF falls back
    to its ``chrome-sandbox`` and stops until root owns it with mode 4755, the error has its path:

    .. code:: sh

        sudo chown root:root path/to/cef/chrome-sandbox
        sudo chmod 4755 path/to/cef/chrome-sandbox

Building
--------

.. note::

    Requires `uv <https://docs.astral.sh/uv/>`_ and a C++ compiler: the Visual Studio Build Tools with the C++
    workload on Windows, GCC on Linux.

.. code:: sh

    uv sync
    uv run python -m examples.cefsimple

The wheels for PyPI leave CEF out:

.. code:: sh

    uvx cibuildwheel --platform windows
    uvx cibuildwheel --platform linux

.. note::

    Linux's wheels are built in the manylinux image, which needs Docker.
