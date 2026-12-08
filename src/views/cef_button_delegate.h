// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include "views/cef_view_delegate.h"

#include "include/views/cef_button.h"
#include "include/views/cef_button_delegate.h"

template <class T>
class CefButtonDelegatePyToCpp : public CefViewDelegatePyToCpp<T>
{
public:
    void
    OnButtonPressed(CefRefPtr<CefButton> button) override
    {
        this->Override("OnButtonPressed", button);
    }

    void
    OnButtonStateChanged(CefRefPtr<CefButton> button) override
    {
        this->Override("OnButtonStateChanged", button);
    }
};
