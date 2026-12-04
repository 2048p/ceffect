# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""ceffect's RECORD, the files pip and uv remove when it's uninstalled."""

import csv
import importlib.metadata
import os
from collections.abc import Iterable


def add(paths: Iterable[str]) -> None:
    update(paths, listed=True)


def remove(paths: Iterable[str]) -> None:
    update(paths, listed=False)


def update(paths: Iterable[str], listed: bool) -> None:
    try:
        distribution = importlib.metadata.distribution('ceffect')
    except importlib.metadata.PackageNotFoundError:
        return

    record = next((file for file in distribution.files or () if file.name == 'RECORD'), None)

    if record is None:
        return

    location = str(distribution.locate_file(record))
    base = str(distribution.locate_file(''))
    names = {os.path.relpath(path, base).replace(os.sep, '/') for path in paths}

    with open(location, newline='') as stream:
        rows = [row for row in csv.reader(stream) if row[0] not in names]

    if listed:
        rows += [[name, '', ''] for name in sorted(names)]

    with open(location, 'w', newline='') as stream:
        csv.writer(stream, lineterminator='\n').writerows(rows)
