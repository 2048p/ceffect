# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from io import BytesIO
from tarfile import TarInfo

import pytest

import cef.binary


def archive(*names):
    archive_file = BytesIO()

    with cef.binary.Archive(fileobj=archive_file, mode='w') as new_archive:
        for name in names:
            new_archive.addfile(TarInfo(name))

    archive_file.seek(0)

    return cef.binary.Archive(fileobj=archive_file)


@pytest.fixture(autouse=True)
def file_names(monkeypatch):
    monkeypatch.setattr(cef.binary, 'FILE_NAMES', ['libcef.dll', 'locales'])
    monkeypatch.setattr(cef.binary, 'which', lambda name: None)


def test_runtime_files_move_to_package_root(tmp_path):
    members = archive(
        'cef_binary/Release/libcef.dll',
        'cef_binary/Resources/locales/en-US.pak',
    ).extract_runtime_files(tmp_path)

    assert [member.name for member in members] == ['libcef.dll', 'locales/en-US.pak']


def test_other_files_are_skipped(tmp_path):
    members = archive(
        'cef_binary/README.txt',
        'cef_binary/include/cef_app.h',
        'cef_binary/Release/cef_sandbox.lib',
    ).extract_runtime_files(tmp_path)

    assert members == []


def test_runtime_files_are_added_to_record(tmp_path):
    binary = cef.binary.Binary()
    binary.path = tmp_path / 'cef'

    record_path = tmp_path / 'ceffect-0.1.0.dist-info' / 'RECORD'
    record_path.parent.mkdir()
    record_path.write_text('cef/__init__.py,,\n')

    binary.install_runtime_files(archive('cef_binary/Resources/locales/en-US.pak'))

    assert record_path.read_text() == 'cef/__init__.py,,\ncef/locales/en-US.pak,,\n'
