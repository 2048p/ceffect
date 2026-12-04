// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_keyboard_handler.h"

class PyCefKeyboardHandler : public PyRefCounted<CefKeyboardHandler>
{
public:
    bool
    OnPreKeyEvent(CefRefPtr<CefBrowser> browser, const CefKeyEvent& event, CefEventHandle os_event,
                  bool* is_keyboard_shortcut) override
    {
        return Override<bool>("OnPreKeyEvent", browser, event, FromHandle(os_event), CType(*is_keyboard_shortcut))
            .value_or(CefKeyboardHandler::OnPreKeyEvent(browser, event, os_event, is_keyboard_shortcut));
    }

    bool
    OnKeyEvent(CefRefPtr<CefBrowser> browser, const CefKeyEvent& event, CefEventHandle os_event) override
    {
        return Override<bool>("OnKeyEvent", browser, event, FromHandle(os_event))
            .value_or(CefKeyboardHandler::OnKeyEvent(browser, event, os_event));
    }
};

