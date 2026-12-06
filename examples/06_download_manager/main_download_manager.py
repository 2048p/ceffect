# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys
from typing import TYPE_CHECKING

import cef
from examples.shared import main as shared

if TYPE_CHECKING:
    from types import CapsuleType

if sys.platform == 'win32':
    # Entry point called by bootstrap.exe when built as a DLL.
    def RunWinMain(
        hInstance: int,
        lpCmdLine: str,
        nCmdShow: int,
        sandbox_info: 'CapsuleType | None',
        version_info: cef.cef_version_info_t,
    ) -> int:
        return shared.wWinMain(hInstance, sandbox_info)

else:
    # Entry point function for all processes.
    def main(argc: int, argv: list[str]) -> int:
        return shared.main(argc, argv)
