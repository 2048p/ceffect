# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""python -m cef, install downloads the CEF this package was built with."""

import os
import tarfile

import click
import pooch

import cef

from ._binary import INSTALLED, find
from ._cef_binary import FILES, NAME, SHA1, URL


@click.group()
@click.version_option(cef.__version__, '-V', '--version', message=f'ceffect %(version)s, {NAME}')
def main() -> None:
    """Tools for helping with ceffect."""


@main.command()
def install() -> None:
    """Downloads the CEF this was built with."""
    folder = find()

    if folder is not None:
        click.echo(f'{NAME} is already in {folder}')
        return

    pooch.retrieve(URL, f'sha1:{SHA1}', f'{NAME}.tar.bz2', os.path.dirname(INSTALLED), unpack, progressbar=True)


def unpack(archive: str, action: str, pup: pooch.Pooch | None) -> str:
    """Pooch processor keeping the files a package built from source has next to _cef."""
    with tarfile.open(archive) as tar:
        tar.extractall(INSTALLED, filter=keep)

    os.remove(archive)
    return INSTALLED


def keep(member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
    """Tar filter for Resources/ and the FILES in Release/, moved out of them."""
    folder, _, name = member.name.partition('/')[2].partition('/')

    if member.isfile() and (folder == 'Resources' or name in FILES):
        return tarfile.data_filter(member.replace(name=name), path)

    return None


if __name__ == '__main__':
    main()
