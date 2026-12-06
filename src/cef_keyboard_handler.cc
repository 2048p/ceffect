// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_keyboard_handler.h"

class CefKeyboardHandlerPyToCpp : public CefPyToCppRefCounted<CefKeyboardHandler>
{
public:
    bool
    OnPreKeyEvent(CefRefPtr<CefBrowser> browser,
                  const CefKeyEvent&    event,
                  CefEventHandle        os_event,
                  bool*                 is_keyboard_shortcut) override
    {
        return Override<bool>(
            "OnPreKeyEvent",
            browser,
            event,
            os_event,
            CefPyOut(*is_keyboard_shortcut))
            .value_or(false);
    }

    bool
    OnKeyEvent(CefRefPtr<CefBrowser> browser,
               const CefKeyEvent&    event,
               CefEventHandle        os_event) override
    {
        return Override<bool>(
            "OnKeyEvent",
            browser,
            event,
            os_event)
            .value_or(false);
    }
};

void
BindCefKeyboardHandler(py::module_& m)
{
    py::class_<
        CefKeyboardHandler,
        CefKeyboardHandlerPyToCpp,
        CefRefPtr<CefKeyboardHandler>>(m, "CefKeyboardHandler")
        .def(py::init<>())
        .def("OnPreKeyEvent", CefPyWrap(&CefKeyboardHandler::OnPreKeyEvent))
        .def("OnKeyEvent",    &CefKeyboardHandler::OnKeyEvent);
}
