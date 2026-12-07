# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

import pytest


def kill(example_process):
    if sys.platform != 'win32':
        os.killpg(example_process.pid, signal.SIGKILL)
        return

    subprocess.run(
        f'taskkill /T /F /PID {example_process.pid}',
    )


@pytest.mark.parametrize(
    'main',
    sorted(Path('examples').glob('*/__main__.py')),
    ids=lambda main: main.parent.name,
)
def test_runs(main, tmp_path):
    shutil.copytree('examples', tmp_path / 'examples')

    stderr_path = tmp_path / 'stderr.log'

    with stderr_path.open('w') as stderr_file:
        example_process = subprocess.Popen(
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
            stderr_file=stderr_file,
            start_new_session=True,
        )

    try:
        assert example_process.wait(10) == 0
    except subprocess.TimeoutExpired:
        kill(example_process)

    assert b'Traceback' not in stderr_path.read_bytes()
