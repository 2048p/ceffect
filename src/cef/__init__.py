"""Python bindings for the Chromium Embedded Framework (CEF)."""

from ._cef import CEF_VERSION, CHROME_VERSION, runtime_version

__all__ = ["CEF_VERSION", "CHROME_VERSION", "runtime_version"]
