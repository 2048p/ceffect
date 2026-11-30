CEF_VERSION: str
"""CEF version the extension was compiled against."""

CHROME_VERSION: str
"""Chromium version the extension was compiled against."""

def runtime_version() -> str:
    """Version of the loaded libcef.dll, as reported by CEF itself."""
