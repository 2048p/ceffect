# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""The python -m cef command. Its install subcommand downloads the CEF this package was built with."""

import argparse
import hashlib
import platform
import shutil
import sys
import tarfile
import urllib.request
from collections.abc import Iterator
from pathlib import Path

import cef

from ._binary import CEF_BINARY, INSTALLED, find

NAME = CEF_BINARY['name']

# The download is unpacked next to its final folder and only renamed into place at the end, so a failed install
# never leaves a half-made folder behind.
ARCHIVE = Path(f'{INSTALLED}.tar.bz2')
PARTIAL = Path(f'{INSTALLED}.partial')


def main() -> None:
    parser = make_parser()
    args = parser.parse_args()

    if args.command == 'install':
        install()
        return

    if args.version:
        show_version()
        return

    parser.print_help()


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog='python -m cef', description='Tools for helping with ceffect')
    parser.add_argument('-v', '--version', action='store_true', help='shows the library version')

    subparsers = parser.add_subparsers(dest='command', title='subcommands')
    subparsers.add_parser('install', help='downloads the CEF this was built with')
    return parser


def show_version() -> None:
    print('- Python v{0.major}.{0.minor}.{0.micro}-{0.releaselevel}'.format(sys.version_info))
    print('- ceffect v{0.major}.{0.minor}.{0.micro}-{0.releaselevel}'.format(cef.version_info))
    print(f'- {NAME}: {find() or "not installed"}')
    print('- system info: {0.system} {0.release} {0.version}'.format(platform.uname()))


def install() -> None:
    existing = find()

    if existing is not None:
        print(f'{NAME} is already in {existing}')
        return

    download()
    extract()
    print(f'{NAME} installed in {Path(INSTALLED).parent}')


def download() -> None:
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)

    print(f'Downloading {NAME}')
    sha1 = fetch(CEF_BINARY['url'], ARCHIVE)

    if sha1 != CEF_BINARY['sha1']:
        ARCHIVE.unlink()
        sys.exit(f"The download doesn't match {NAME}'s SHA1, nothing was installed")


def fetch(url: str, path: Path) -> str:
    """Downloads url into path, printing the progress, and returns its SHA1."""
    sha1 = hashlib.sha1()

    with urllib.request.urlopen(url) as response, path.open('wb') as file:
        size = int(response.headers.get('Content-Length', 0)) / 1e6

        while data := response.read(1 << 20):
            sha1.update(data)
            file.write(data)
            print(f'\r{file.tell() / 1e6:.0f} of {size:.0f} MB', end='', flush=True)

    print()
    return sha1.hexdigest()


def extract() -> None:
    shutil.rmtree(PARTIAL, ignore_errors=True)

    if args.command == 'install':
        install()
    elif args.version:
        show_version()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
