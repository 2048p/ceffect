# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from collections.abc import Callable

import cef

# This file declares methods that must be implemented in each executable
# target. CefApp is a global singleton that controls process-specific
# behaviors. The returned CefApp instance will be passed to CefExecuteProcess()
# and/or CefInitialize() by the program entry point implementation. On Linux
# and Windows a single executable is used for all processes. On macOS a
# separate helper executable is used for sub-processes.

# Called in the main browser process to create the CefApp for that process.
CreateBrowserProcessApp: Callable[[], cef.CefApp | None]

# Called in the renderer sub-process to create the CefApp for that process.
CreateRendererProcessApp: Callable[[], cef.CefApp | None]

# Called in other sub-processes to create the CefApp for that process.
CreateOtherProcessApp: Callable[[], cef.CefApp | None]
