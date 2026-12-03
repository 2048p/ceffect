# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef

from .scheme_strings import kScheme, kSchemeRegistrationOptions


# Implementation of CefApp for all subprocesses.
class SubprocessApp(cef.CefApp):
    # CefApp methods:
    def OnRegisterCustomSchemes(self, registrar: cef.CefSchemeRegistrar) -> None:
        # Register the custom scheme as standard and secure.
        # Must be the same implementation in all processes.
        registrar.AddCustomScheme(kScheme, kSchemeRegistrationOptions)


def CreateRendererProcessApp() -> cef.CefApp | None:
    return SubprocessApp()


def CreateOtherProcessApp() -> cef.CefApp | None:
    return SubprocessApp()
