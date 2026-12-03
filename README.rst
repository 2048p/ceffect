ceffect
=======

Bindings for the `Chromium Embedded Framework <https://github.com/chromiumembedded/cef>`_ (CEF) in Python.
Installed as ``ceffect``, imported as ``cef``.

The API is a 1 to 1 translation of CEF: same names, same signatures and the same documentation,
so the `CEF docs <https://cef-builds.spotifycdn.com/docs/stable.html>`_ apply directly.

Building
--------

Requires `uv <https://docs.astral.sh/uv/>`_ and the Visual Studio Build Tools with the C++ workload.

.. code:: sh

    uv sync
    uv run python -m examples.cefsimple
