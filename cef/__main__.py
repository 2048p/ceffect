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
from pathlib import Path

import cef

from ._binary import CEF_BINARY, INSTALLED, find

NAME = CEF_BINARY['name']


def main() -> None:
    parser = argparse.ArgumentParser(prog='python -m cef', description='Tools for helping with ceffect')
    parser.add_argument('-v', '--version', action='store_true', help='shows the library version')
    subparsers = parser.add_subparsers(dest='command', title='subcommands')
    subparsers.add_parser('install', help='downloads the CEF this was built with')
    args = parser.parse_args()

    if args.command == 'install':
        install()
    elif args.version:
        show_version()
    else:
        parser.print_help()


def show_version() -> None:
    print('- Python v{0.major}.{0.minor}.{0.micro}-{0.releaselevel}'.format(sys.version_info))
    print('- ceffect v{0.major}.{0.minor}.{0.micro}-{0.releaselevel}'.format(cef.version_info))
    print(f'- {NAME}: {find() or "not installed"}')
    print('- system info: {0.system} {0.release} {0.version}'.format(platform.uname()))


def install() -> None:
    if folder := find():
        print(f'{NAME} is already in {folder}')
        return

    # Downloaded and unpacked next to its folder, then renamed into place, so a failed install leaves nothing behind.
    archive = Path(f'{INSTALLED}.tar.bz2')
    partial = Path(f'{INSTALLED}.partial')
    archive.parent.mkdir(parents=True, exist_ok=True)
    sha1 = hashlib.sha1()

    print(f'Downloading {NAME}')
    with urllib.request.urlopen(CEF_BINARY['url']) as response, archive.open('wb') as file:
        size = int(response.headers.get('Content-Length', 0)) / 1e6
        while data := response.read(1 << 20):
            sha1.update(data)
            file.write(data)
            print(f'\r{file.tell() / 1e6:.0f} of {size:.0f} MB', end='', flush=True)
    print()

    if sha1.hexdigest() != CEF_BINARY['sha1']:
        archive.unlink()
        sys.exit(f"The download doesn't match {NAME}'s SHA1, nothing was installed")

    shutil.rmtree(partial, ignore_errors=True)
    with tarfile.open(archive, 'r:bz2') as tar:
        tar.extractall(partial, filter=keep)

    archive.unlink()
    partial.rename(INSTALLED)
    print(f'{NAME} installed in {partial.parent}')


def keep(member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
    """tarfile's data filter for only the files a package built from source has next to _cef, renamed to their path
    there. Paths in the archive look like cef_binary_<version>_<platform>_minimal/Release/libcef.dll."""
    folder, _, name = member.name.partition('/')[2].partition('/')

    if not member.isfile():
        return None

    if folder == 'Resources' or folder == 'Release' and name in CEF_BINARY['files']:
        return tarfile.data_filter(member.replace(name=name), path)

    return None


if __name__ == '__main__':
    main()
