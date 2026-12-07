# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

import pytest


def kill(process):
    if sys.platform == 'win32':
        subprocess.run(
            f'taskkill /T /F /PID {process.pid}',
        )
    else:
        os.killpg(process.pid, signal.SIGKILL)


@pytest.mark.parametrize(
    'main',
    sorted(Path('examples').glob('*/__main__.py')),
    ids=lambda main: main.parent.name,
)
def test_runs(main, tmp_path):
    shutil.copytree('examples', tmp_path / 'examples')
    log = tmp_path / 'stderr.log'

    with log.open('w') as stderr:
        process = subprocess.Popen(
            [
                sys.executable,
                '-m',
                f'examples.{main.parent.name}',
            ],
            cwd=tmp_path,
            env={
                **os.environ,
                'PYTHONPATH': str(tmp_path),
            },
            stderr=stderr,
            start_new_session=True,
        )

    try:
        assert process.wait(10) == 0
    except subprocess.TimeoutExpired:
        kill(process)

    assert b'Traceback' not in log.read_bytes()
