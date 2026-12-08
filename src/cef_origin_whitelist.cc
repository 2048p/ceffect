// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_origin_whitelist.h"

void
BindCefOriginWhitelist(py::module_& m)
{
    m.def("CefAddCrossOriginWhitelistEntry",    &CefAddCrossOriginWhitelistEntry);
    m.def("CefRemoveCrossOriginWhitelistEntry", &CefRemoveCrossOriginWhitelistEntry);
    m.def("CefClearCrossOriginWhitelist",       &CefClearCrossOriginWhitelist);
}
