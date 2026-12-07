# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""Checks that every example runs.

Each runs from a copy of examples/, away from the checkout's cef/, and
passes when it's still running after 10 seconds or exited with 0, like
the page scraper once it's done.
"""

import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

import pytest


def examples() -> list[str]:
    """Returns the names of the examples, like ``minimal``."""
    folder = Path(__file__).parents[1] / 'examples'
    return sorted(path.parent.name for path in folder.glob('*/__main__.py'))


def kill(process: subprocess.Popen[bytes]) -> None:
    """Kills ``process`` and the CEF processes it started."""
    if sys.platform == 'win32':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(process.pid)])
    else:
        os.killpg(process.pid, signal.SIGKILL)


@pytest.mark.parametrize('name', examples())
def test_runs(name: str, tmp_path: Path) -> None:
    """Fails when the example exits within 10 seconds with an error."""
    shutil.copytree(
        Path(__file__).parents[1] / 'examples',
        tmp_path / 'examples',
    )
    process = subprocess.Popen(
        [sys.executable, '-m', f'examples.{name}'],
        cwd=tmp_path,
        env=os.environ | {'PYTHONPATH': str(tmp_path)},
        start_new_session=True,
    )

    try:
        assert process.wait(10) == 0
    except subprocess.TimeoutExpired:
        kill(process)
