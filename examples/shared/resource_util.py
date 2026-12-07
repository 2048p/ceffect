# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# C++ builds the resources into the executable on Windows and reads them from
# files elsewhere. Python has no executable to build them into, so it always
# reads them from files, like CEF's resource_util_posix.cc does.

import sys
from pathlib import Path

import cef

# Origin for loading local test resources.
kTestOrigin = 'https://example.com/'


# Returns the directory containing resource files: the resources/ folder next to
# the example being run, like C++ finds them next to its executable.
def GetResourceDir() -> str | None:
    main_script = Path(sys.argv[0])

    if not main_script.is_file():
        return None

    return str(main_script.parent / 'resources')


def GetUrlWithoutQueryOrFragment(url: str) -> str:
    # Find the first instance of '?' or '#'.
    positions = [position for position in (url.find('?'), url.find('#')) if position >= 0]

    if not positions:
        return url

    return url[: min(positions)]


# Returns the resource path for |url|. Returns None if |url| is not a resource.
def GetResourcePath(url: str) -> str | None:
    if not url.startswith(kTestOrigin):
        return None

    return GetUrlWithoutQueryOrFragment(url)[len(kTestOrigin) :]


# Determine the mime type based on |resource_path|'s file extension.
def GetMimeType(resource_path: str) -> str:
    sep = resource_path.rfind('.')
    if sep >= 0:
        mime_type = cef.CefGetMimeType(resource_path[sep + 1 :])
        if mime_type:
            return mime_type
    return 'text/html'


# Retrieve |resource_path| contents. Returns None if the resource is not found.
def GetResourceString(resource_path: str) -> bytes | None:
    path = GetResourceDir()
    if not path:
        return None

    try:
        return (Path(path) / resource_path).read_bytes()
    except OSError:
        return None


# Retrieve |resource_path| contents as a CefStreamReader. Returns None if the
# resource is not found.
def GetResourceReader(resource_path: str) -> cef.CefStreamReader | None:
    path = GetResourceDir()
    if not path:
        return None

    path = str(Path(path) / resource_path)
    if not Path(path).is_file():
        return None

    return cef.CefStreamReader.CreateForFile(path)


# Retrieve |resource_path| contents as a CefResourceHandler. Returns None if the
# resource is not found.
def GetResourceHandler(resource_path: str) -> cef.CefResourceHandler | None:
    reader = GetResourceReader(resource_path)
    if not reader:
        return None

    return cef.CefStreamResourceHandler(GetMimeType(resource_path), reader)
