# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

"""python -m cef install: downloads the CEF this was built with, the same archive CMakeLists.txt does, and keeps the
files a package built from source would have next to _cef."""

import hashlib
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path

from ._binary import CEF_BINARY, FOLDER, INSTALLED, LIBCEF


def install() -> int:
    if (FOLDER / LIBCEF).is_file():
        print(f'{FOLDER} already has CEF, it was built with it')
        return 0

    if (INSTALLED / LIBCEF).is_file():
        print(f'{INSTALLED.name} is already installed in {INSTALLED.parent}')
        return 0

    # The archive next to where it goes, only extracted once its hash checks out.
    download = INSTALLED.with_name(f'{INSTALLED.name}.tar.bz2')
    download.parent.mkdir(parents=True, exist_ok=True)
    sha1 = hashlib.sha1()

    print(f'Downloading {INSTALLED.name}')
    with urllib.request.urlopen(CEF_BINARY['url']) as response, download.open('wb') as file:
        size = int(response.headers.get('Content-Length', 0)) / 1e6
        while data := response.read(1 << 20):
            sha1.update(data)
            file.write(data)
            print(f'\r{file.tell() / 1e6:.0f} of {size:.0f} MB', end='', flush=True)
    print()

    if sha1.hexdigest() != CEF_BINARY['sha1']:
        download.unlink()
        print(f"The download doesn't match {INSTALLED.name}'s SHA1, nothing was installed", file=sys.stderr)
        return 1

    # Extracted next to it too and moved there when done.
    partial = INSTALLED.with_name(f'{INSTALLED.name}.partial')
    shutil.rmtree(partial, ignore_errors=True)
    files = set(CEF_BINARY['files'])

    with tarfile.open(download, 'r:bz2') as archive:
        for member in archive:
            # cef_binary_<version>_<platform>_minimal/Release/libcef.dll, .../Resources/locales/en-US.pak...
            parts = Path(member.name).parts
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
    partial.rename(INSTALLED)
    print(f'{INSTALLED.name} installed in {INSTALLED.parent}')
    return 0


if sys.argv[1:] != ['install']:
    print('usage: python -m cef install', file=sys.stderr)
    sys.exit(2)

sys.exit(install())
