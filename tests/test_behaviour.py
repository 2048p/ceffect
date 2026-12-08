# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

EXPECTED = {
    'uri_encode': 'a%20b%2Fc',
    'mime_type': 'text/html',
    'base64': 'Y2VmZmVjdA==',
    'dictionary': [42, 'cef', 2],
    'command_line': [True, 'en'],
    'task_order': [1, 2],
    'page_title': 'ceffect',
    'page_status': 200,
    'page_source_has_marker': True,
}


@pytest.fixture(scope='module')
def results(tmp_path_factory):
    folder = tmp_path_factory.mktemp('behaviour')
    results_path = folder / 'results.json'

    subprocess.run(
        [sys.executable, '-m', 'behaviour'],
        cwd=Path(__file__).parent,
        env={
            **os.environ,
            'CEFFECT_TEST_RESULTS': str(results_path),
            'CEFFECT_TEST_CACHE': str(folder / 'cache'),
            'PYTHONPATH': str(Path(__file__).parent),
        },
        timeout=60,
    )

    return json.loads(results_path.read_text())


@pytest.mark.parametrize('name', EXPECTED)
def test_answer(results, name):
    assert results.get(name) == EXPECTED[name]
