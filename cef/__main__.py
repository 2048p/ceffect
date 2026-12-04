# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import csv
import importlib.metadata
import os
import shutil
import subprocess
import tarfile
import tempfile
from collections.abc import Iterator

import click
import pooch

import cef

from ._binary import FOLDER, installed
from ._cef_binary import FILES, NAME, SHA1, STRIP, URL


@click.group(help='Tools for helping with ceffect.')
@click.version_option(cef.__version__, '-V', '--version', message=f'ceffect %(version)s, {NAME}')
def main() -> None:
    pass


@main.command(help='Downloads the CEF this was built with into the package.')
def install() -> None:
    if installed():
        click.echo(f'{NAME} is already in {FOLDER}')
        return

    # Nothing goes in place until the archive matched its SHA1.
    with tempfile.TemporaryDirectory(dir=FOLDER) as folder:
        archive = pooch.retrieve(URL, f'sha1:{SHA1}', path=folder, progressbar=True)

        with tarfile.open(archive) as tar:
            tar.extractall(folder, filter=runtime_files)

        os.remove(archive)

        # Linux's libcef.so comes with 1.1 GB of debug info, the bundled build strips it too.
        if strip := shutil.which('strip'):
            for name in STRIP:
                subprocess.run([strip, '--strip-unneeded', os.path.join(folder, name)], check=True)

        for name in os.listdir(folder):
            remove(os.path.join(FOLDER, name))
            os.replace(os.path.join(folder, name), os.path.join(FOLDER, name))

    record(add=True)
    click.echo(f'{NAME} is in {FOLDER}')


@main.command(help='Removes CEF from the package, ceffect stays.')
def uninstall() -> None:
    record(add=False)

    for name in FILES:
        remove(os.path.join(FOLDER, name))

    click.echo(f'{NAME} was removed from {FOLDER}')


def runtime_files(member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
    """What CEF's own samples copy next to their executable: Release's binaries and the resources."""
    parts = member.name.split('/')[1:]

    if len(parts) > 1 and parts[0] in ('Release', 'Resources') and parts[1] in FILES:
        return tarfile.data_filter(member.replace(name='/'.join(parts[1:])), path)

    return None


def record(add: bool) -> None:
    """Lists CEF's files in ceffect's RECORD, which pip and uv remove on uninstall."""
    try:
        distribution = importlib.metadata.distribution('ceffect')
    except importlib.metadata.PackageNotFoundError:
        return

    path = next((file for file in distribution.files or () if file.name == 'RECORD'), None)

    if path is None:
        return

    record = str(distribution.locate_file(path))
    base = str(distribution.locate_file(''))
    names = {os.path.relpath(file, base).replace(os.sep, '/') for file in files()}

    with open(record, newline='') as stream:
        rows = [row for row in csv.reader(stream) if row[0] not in names]

    if add:
        rows += [[name, '', ''] for name in sorted(names)]

    with open(record, 'w', newline='') as stream:
        csv.writer(stream, lineterminator='\n').writerows(rows)


def files() -> Iterator[str]:
    """CEF's files in the package."""
    for name in FILES:
        path = os.path.join(FOLDER, name)

        if os.path.isfile(path):
            yield path

        for root, _, children in os.walk(path):
            yield from (os.path.join(root, child) for child in children)


def remove(path: str) -> None:
    if os.path.isdir(path):
        shutil.rmtree(path)
    elif os.path.exists(path):
        os.remove(path)


if __name__ == '__main__':
    main()
