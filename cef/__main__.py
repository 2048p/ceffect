# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import click

import cef

from .build import Build

build = Build.current()


@click.group(help='Tools for helping with ceffect.')
@click.version_option(cef.__version__, '-V', '--version', message=f'ceffect %(version)s, {build.name}')
def main() -> None:
    pass


@main.command(help='Downloads the CEF build ceffect was made with into the package.')
def install() -> None:
    if build.installed:
        click.echo(f'{build.name} is already in {build.folder}')
        return

    build.install()
    click.echo(f'{build.name} is in {build.folder}')


@main.command(help='Removes CEF from the package, ceffect stays.')
def uninstall() -> None:
    build.uninstall()
    click.echo(f'{build.name} was removed from {build.folder}')


if __name__ == '__main__':
    main()
