# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""python -m cef install downloads the CEF this was built with, the same archive CMakeLists.txt does, and keeps the
files a package built from source would have next to _cef."""

import argparse
import hashlib
import platform
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path

import cef

from ._binary import CEF_BINARY, FOLDER, INSTALLED, is_bundled, is_installed


def show_version() -> None:
    if is_bundled():
        where = 'built with it'
    elif is_installed():
        where = f'installed in {Path(INSTALLED).parent}'
    else:
        where = 'not installed'

    print('- Python v{0.major}.{0.minor}.{0.micro}-{0.releaselevel}'.format(sys.version_info))
    print('- ceffect v{0.major}.{0.minor}.{0.micro}-{0.releaselevel}'.format(cef.version_info))
    print(f"- {CEF_BINARY['name']}, {where}")
    print('- system info: {0.system} {0.release} {0.version}'.format(platform.uname()))


def install() -> None:
    installed = Path(INSTALLED)

    if is_bundled():
        print(f'{FOLDER} already has CEF, it was built with it')
        return

    if is_installed():
        print(f'{installed.name} is already installed in {installed.parent}')
        return

    # The archive next to where it goes, only extracted once its hash checks out.
    download = installed.with_name(f'{installed.name}.tar.bz2')
    download.parent.mkdir(parents=True, exist_ok=True)
    sha1 = hashlib.sha1()

    print(f'Downloading {installed.name}')
    with urllib.request.urlopen(CEF_BINARY['url']) as response, download.open('wb') as file:
        size = int(response.headers.get('Content-Length', 0)) / 1e6
        while data := response.read(1 << 20):
            sha1.update(data)
            file.write(data)
            print(f'\r{file.tell() / 1e6:.0f} of {size:.0f} MB', end='', flush=True)
    print()

    if sha1.hexdigest() != CEF_BINARY['sha1']:
        download.unlink()
        sys.exit(f"The download doesn't match {installed.name}'s SHA1, nothing was installed")

    # Extracted next to it too and moved there when done.
    partial = installed.with_name(f'{installed.name}.partial')
    shutil.rmtree(partial, ignore_errors=True)

    with tarfile.open(download, 'r:bz2') as archive:
        for member in archive:
            # cef_binary_<version>_<platform>_minimal/Release/libcef.dll, .../Resources/locales/en-US.pak...
            parts = PurePosixPath(member.name).parts
            if len(parts) < 3 or '..' in parts or not member.isfile():
                continue
            if parts[1] == 'Resources' or (parts[1] == 'Release' and parts[2] in files):
                target = partial.joinpath(*parts[2:])
                target.parent.mkdir(parents=True, exist_ok=True)
                source = archive.extractfile(member)
                assert source
                with source, target.open('wb') as destination:
                    shutil.copyfileobj(source, destination)
                target.chmod(member.mode)

    download.unlink()
    partial.rename(installed)
    print(f'{installed.name} installed in {installed.parent}')


def add_install_args(subparser: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    parser = subparser.add_parser('install', help='downloads the CEF this was built with')
    parser.set_defaults(func=install)


def parse_args() -> tuple[argparse.ArgumentParser, argparse.Namespace]:
    parser = argparse.ArgumentParser(prog='python -m cef', description='Tools for helping with ceffect')
    parser.add_argument('-v', '--version', action='store_true', help='shows the library version')
    parser.set_defaults(func=core)

    subparser = parser.add_subparsers(dest='subcommand', title='subcommands')
    add_install_args(subparser)
    return parser, parser.parse_args()


def main() -> None:
    parser, args = parse_args()
    args.func(parser, args)


if __name__ == '__main__':
    main()
