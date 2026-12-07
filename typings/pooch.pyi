# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# The part of pooch ceffect calls, pooch ships no types.

from os import PathLike

def retrieve(
    url: str,
    known_hash: str | None,
    fname: str | None = None,
    path: str | PathLike[str] | None = None,
    progressbar: bool = False,
) -> str: ...
