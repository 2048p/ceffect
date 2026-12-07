// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include "cef_python.h"

#include "include/views/cef_view.h"
#include "include/views/cef_view_delegate.h"

template <class T>
class CefViewDelegatePyToCpp : public CefPyToCppRefCounted<T>
{
public:
    CefSize
    GetPreferredSize(CefRefPtr<CefView> view) override
    {
        return this->template Override<CefSize>(
            "GetPreferredSize",
            view)
            .value_or(CefSize());
    }

    CefSize
    GetMinimumSize(CefRefPtr<CefView> view) override
    {
        return this->template Override<CefSize>(
            "GetMinimumSize",
            view)
            .value_or(CefSize());
    }

    CefSize
    GetMaximumSize(CefRefPtr<CefView> view) override
    {
        return this->template Override<CefSize>(
            "GetMaximumSize",
            view)
            .value_or(CefSize());
    }

    int
    GetHeightForWidth(CefRefPtr<CefView> view, int width) override
    {
        return this->template Override<int>(
            "GetHeightForWidth",
            view,
            width)
            .value_or(0);
    }

    void
    OnParentViewChanged(CefRefPtr<CefView> view,
                        bool               added,
                        CefRefPtr<CefView> parent) override
    {
        this->Override("OnParentViewChanged", view, added, parent);
    }

    void
    OnChildViewChanged(CefRefPtr<CefView> view,
                       bool               added,
                       CefRefPtr<CefView> child) override
    {
        this->Override("OnChildViewChanged", view, added, child);
    }

    void
    OnWindowChanged(CefRefPtr<CefView> view, bool added) override
    {
        this->Override("OnWindowChanged", view, added);
    }

    void
    OnLayoutChanged(CefRefPtr<CefView> view, const CefRect& new_bounds) override
    {
        this->Override("OnLayoutChanged", view, new_bounds);
    }

    void
    OnFocus(CefRefPtr<CefView> view) override
    {
        this->Override("OnFocus", view);
    }

    void
    OnBlur(CefRefPtr<CefView> view) override
    {
        this->Override("OnBlur", view);
    }

    void
    OnThemeChanged(CefRefPtr<CefView> view) override
    {
        this->Override("OnThemeChanged", view);
    }
};
