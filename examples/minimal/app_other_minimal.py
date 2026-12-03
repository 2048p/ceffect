# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import app_factory


# No CefApp for other subprocesses.
def CreateOtherProcessApp() -> cef.CefApp | None:
    return None


app_factory.CreateOtherProcessApp = CreateOtherProcessApp
