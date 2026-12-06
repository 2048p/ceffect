# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefBaseTime:
    """
    Represents a wall clock time in UTC. Values are not guaranteed to be
    monotonically non-decreasing and are subject to large amounts of skew.
    Time is stored internally as microseconds since the Windows epoch (1601).

    This is equivalent of Chromium `base::Time` (see base/time/time.h).
    """

    val: int

    def __init__(self, /) -> None: ...
    @staticmethod
    def Now() -> CefBaseTime: ...
