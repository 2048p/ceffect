# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from collections.abc import Callable

from ..cef_task import CefTask

def CefCreateClosureTask(closure: Callable[[], object], /) -> CefTask:
    """
    Create a CefTask that wraps a base::[Once|Repeating]Closure. Can be used in
    combination with CefTaskRunner.
    """
