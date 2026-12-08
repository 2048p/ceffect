# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .internal.cef_string_wrappers import CefString
from .internal.cef_types import cef_path_key_t

PathKey: TypeAlias = cef_path_key_t

def CefGetPath(key: PathKey, path: CefString, /) -> bool:
    """
    Retrieve the path associated with the specified |key|. Returns true on
    success. Can be called on any thread in the browser process.
    """
