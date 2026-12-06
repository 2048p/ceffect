# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Writes ceffect's status page: how much of CEF's API is bound, header by header.

python .github/status/status.py <CEF's include folder> <stubs> <stubs from 7 days ago> <output folder>
"""

import json
import sys
from pathlib import Path

import api
import page


def badge(label: str, message: str, color: str) -> str:
    """A shields.io endpoint badge."""
    return json.dumps({'schemaVersion': 1, 'label': label, 'message': message, 'color': color})


def color_of(percent: float) -> str:
    """Green when most of the API is bound, orange when little is."""
    for limit, color in ((90, 'brightgreen'), (60, 'green'), (30, 'yellow')):
        if percent >= limit:
            return color

    return 'orange'


def main(include: Path, stubs: Path, previous: Path, output: Path) -> None:
    headers = api.read(include, stubs)
    before = {header.name: header.methods for header in api.read(include, previous)}

    done, total = api.totals(headers)
    percent = 100 * done / total
    started = sum(header.done > 0 for header in headers)
    added = sum(bound and not before[header.name][name] for header in headers for name, bound in header.methods.items())

    (output / 'badges').mkdir(parents=True, exist_ok=True)
    (output / 'badges' / 'api.json').write_text(badge('CEF API', f'{percent:.2f}%', color_of(percent)))
    (output / 'badges' / 'headers.json').write_text(badge('headers', f'{started}/{len(headers)}', 'blue'))
    (output / 'badges' / 'added.json').write_text(badge('last 7 days', f'+{added} methods', 'blue'))
    (output / 'status.json').write_text(json.dumps({header.name: header.methods for header in headers}))
    (output / 'index.html').write_text(page.render(headers), encoding='utf-8')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:5]))
