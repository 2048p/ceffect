# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class cef_version_info_t:
    """
    Structure representing all CEF version information.
    """

    def __init__(self, /) -> None: ...

    size: int
    """
    Size of this structure.
    """

    cef_version_major: int
    cef_version_minor: int
    cef_version_patch: int
    cef_commit_number: int
    chrome_version_major: int
    chrome_version_minor: int
    chrome_version_build: int
    chrome_version_patch: int

    sandbox_compat_hash: str
    """
    Sandbox compatibility hash (Windows only, empty on other platforms).
    """

def cef_version_info_all(info: cef_version_info_t, /) -> None:
    """
    Return all CEF version information for the libcef library.
    """
