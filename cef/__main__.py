# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import argparse
import csv
import hashlib
import importlib.metadata
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from collections.abc import Iterable
from http.client import HTTPResponse

import cef

from ._binary import FOLDER, installed
from ._cef_binary import FILES, NAME, SHA1, STRIP, URL


def main() -> None:
    parser = argparse.ArgumentParser(prog='python -m cef', description='Tools for helping with ceffect.')
    parser.add_argument('-V', '--version', action='version', version=f'ceffect {cef.__version__}, {NAME}')

    commands = parser.add_subparsers(required=True)
    commands.add_parser('install', help='Downloads the CEF this was built with next to it.').set_defaults(run=install)
    commands.add_parser('uninstall', help='Removes CEF, ceffect stays.').set_defaults(run=uninstall)

    parser.parse_args().run()


def install() -> None:
    if installed():
        print(f'{NAME} is already in {FOLDER}')
        return

    # Nothing goes in place until the whole archive matched its SHA1.
    with tempfile.TemporaryDirectory(dir=FOLDER) as folder:
        download(folder)

        # Linux's libcef.so comes with 1.1 GB of debug info, the bundled build strips it too.
        if strip := shutil.which('strip'):
            for name in STRIP:
                subprocess.run([strip, '--strip-unneeded', os.path.join(folder, name)], check=True)

        for name in os.listdir(folder):
            remove(os.path.join(FOLDER, name))
            os.replace(os.path.join(folder, name), os.path.join(FOLDER, name))

    record(add=True)
    print(f'{NAME} is in {FOLDER}')


def uninstall() -> None:
    record(add=False)

    for name in FILES:
        remove(os.path.join(FOLDER, name))

    print(f'{NAME} was removed from {FOLDER}')




def runtime_files(member: tarfile.TarInfo, path: str) -> tarfile.TarInfo | None:
    folder, _, name = member.name.partition('/')[2].partition('/')

    if member.isfile() and (folder == 'Resources' or name in FILES):
        return tarfile.data_filter(member.replace(name=name), path)

    return None


if __name__ == '__main__':
    main()
