# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys
from os import environ
from pathlib import Path
from shutil import copytree
from subprocess import Popen, TimeoutExpired, run
from sys import executable

import pytest


def kill(example_process):
    if sys.platform == 'win32':
        run(['taskkill', '/T', '/F', '/PID', f'{example_process.pid}'])
        return

    from os import killpg
    from signal import SIGKILL

    killpg(example_process.pid, SIGKILL)


@pytest.mark.parametrize(
    'main_path',
    sorted(Path(__file__).parents[1].glob('examples/*/__main__.py')),
    ids=lambda main_path: main_path.parent.name,
)
def test_runs(main_path, tmp_path):
    copytree(main_path.parents[1], tmp_path / 'examples')

    stderr_path = tmp_path / 'stderr.log'

    with stderr_path.open('w') as stderr_file:
        example_process = Popen(
            args=[executable, '-m', f'examples.{main_path.parent.name}'],
            cwd=tmp_path,
            env=environ | {'PYTHONPATH': f'{tmp_path}'},
            stderr=stderr_file,
            start_new_session=True,
        )

    try:
        assert example_process.wait(10) == 0
    except TimeoutExpired:
        kill(example_process)
        example_process.wait()

    assert b'Traceback' not in stderr_path.read_bytes()
