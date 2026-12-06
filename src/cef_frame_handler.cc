// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_frame_handler.h"

class CefFrameHandlerPyToCpp : public CefPyToCppRefCounted<CefFrameHandler>
{
public:
    void
    OnFrameCreated(CefRefPtr<CefBrowser> browser,
                   CefRefPtr<CefFrame>   frame) override
    {
        Override("OnFrameCreated", browser, frame);
    }

    void
    OnFrameDestroyed(CefRefPtr<CefBrowser> browser,
                     CefRefPtr<CefFrame>   frame) override
    {
        Override("OnFrameDestroyed", browser, frame);
    }

    void
    OnFrameAttached(CefRefPtr<CefBrowser> browser,
                    CefRefPtr<CefFrame>   frame,
                    bool                  reattached) override
    {
        Override("OnFrameAttached", browser, frame, reattached);
    }

    void
    OnFrameDetached(CefRefPtr<CefBrowser> browser,
                    CefRefPtr<CefFrame>   frame) override
    {
        Override("OnFrameDetached", browser, frame);
    }

    void
    OnMainFrameChanged(CefRefPtr<CefBrowser> browser,
                       CefRefPtr<CefFrame>   old_frame,
                       CefRefPtr<CefFrame>   new_frame) override
    {
        Override("OnMainFrameChanged", browser, old_frame, new_frame);
    }
};

void
BindCefFrameHandler(py::module_& m)
{
    py::class_<
        CefFrameHandler,
        CefFrameHandlerPyToCpp,
        CefRefPtr<CefFrameHandler>>(m, "CefFrameHandler")
        .def(py::init<>())
        .def("OnFrameCreated",     &CefFrameHandler::OnFrameCreated)
        .def("OnFrameDestroyed",   &CefFrameHandler::OnFrameDestroyed)
        .def("OnFrameAttached",    &CefFrameHandler::OnFrameAttached)
        .def("OnFrameDetached",    &CefFrameHandler::OnFrameDetached)
        .def("OnMainFrameChanged", &CefFrameHandler::OnMainFrameChanged);
}
