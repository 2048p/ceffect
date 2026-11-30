cef.py
======

Bindings for the `Chromium Embedded Framework <https://github.com/chromiumembedded/cef>`_ (CEF) in Python.

Building
--------

Requires `uv <https://docs.astral.sh/uv/>`_ and the Visual Studio Build Tools with the C++ workload.
The first build downloads CEF into ``third_party/``.

.. code:: sh

    uv sync
    uv run python -c "import cef; print(cef.runtime_version())"
