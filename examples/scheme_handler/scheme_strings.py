# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import cef

kScheme = 'client'
kDomain = 'tests'
kFileName = 'scheme_handler.html'

# Used to register a custom scheme as standard and secure.
kSchemeRegistrationOptions = (
    cef.CEF_SCHEME_OPTION_STANDARD
    | cef.CEF_SCHEME_OPTION_SECURE
    | cef.CEF_SCHEME_OPTION_CORS_ENABLED
    | cef.CEF_SCHEME_OPTION_FETCH_ENABLED
)
