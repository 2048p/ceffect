// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_find_handler.h"

class CefFindHandlerPyToCpp : public CefPyToCppRefCounted<CefFindHandler>
{
public:
    void
    OnFindResult(CefRefPtr<CefBrowser> browser,
                 int                   identifier,
                 int                   count,
                 const CefRect&        selectionRect,
                 int                   activeMatchOrdinal,
                 bool                  finalUpdate) override
    {
        Override(
            "OnFindResult",
            browser,
            identifier,
            count,
            selectionRect,
            activeMatchOrdinal,
            finalUpdate);
    }
};

void
BindCefFindHandler(py::module_& m)
{
    py::class_<
        CefFindHandler,
        CefFindHandlerPyToCpp,
        CefRefPtr<CefFindHandler>>(m, "CefFindHandler")
        .def(py::init<>())
        .def("OnFindResult", &CefFindHandler::OnFindResult);
}
