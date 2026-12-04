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

CEF is too big for PyPI, ``python -m cef install`` downloads the build ceffect was made with from CEF's own builds
(checked against its SHA1) into a folder every environment shares: ``%LOCALAPPDATA%\ceffect`` on Windows,
``~/.cache/ceffect`` on Linux, or wherever ``CEFFECT_CEF_PATH`` says. Built from source, CEF is already in the package.

Linux
-----

x64 with X11 (Wayland desktops run it through XWayland). CEF needs a few of the desktop's libraries, most
desktops already have them:

.. code:: sh

    # Debian, Ubuntu, Pop!_OS, Mint (libasound2t64 instead of libasound2 since Ubuntu 24.04)
    sudo apt install libnss3 libatk-bridge2.0-0 libcups2 libgbm1 libxkbcommon0 libxcomposite1 libxdamage1 libxrandr2 libxfixes3 libpango-1.0-0 libcairo2 libasound2
    # Fedora, RHEL, Rocky, Alma
    sudo dnf install nss at-spi2-atk cups-libs mesa-libgbm libxkbcommon libXcomposite libXdamage libXrandr pango cairo alsa-lib
    # Arch, Manjaro
    sudo pacman -S --needed nss at-spi2-core libcups mesa libxkbcommon libxcomposite libxdamage libxrandr pango cairo alsa-lib

Building
--------

Requires `uv <https://docs.astral.sh/uv/>`_ and a C++ compiler: the Visual Studio Build Tools with the C++ workload
on Windows, GCC on Linux.

.. code:: sh

    uv sync
    uv run python -m examples.cefsimple

The wheels for PyPI leave CEF out, Linux's are built in the manylinux image (needs Docker):

.. code:: sh

    uvx cibuildwheel --platform windows
    uvx cibuildwheel --platform linux
