# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef
from examples.shared import app_factory


# No CefApp for the renderer subprocess.
def CreateRendererProcessApp() -> cef.CefApp | None:
    return None


app_factory.CreateRendererProcessApp = CreateRendererProcessApp
