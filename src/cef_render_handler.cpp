// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_render_handler.h"

class PyCefRenderHandler : public PyRefCounted<CefRenderHandler>
{
public:
    bool
    GetRootScreenRect(CefRefPtr<CefBrowser> browser, CefRect& rect) override
    {
        return Override<bool>("GetRootScreenRect", browser, &rect)
            .value_or(CefRenderHandler::GetRootScreenRect(browser, rect));
    }

    void
    GetViewRect(CefRefPtr<CefBrowser> browser, CefRect& rect) override
    {
        Override("GetViewRect", browser, &rect);
    }

    bool
    GetScreenPoint(CefRefPtr<CefBrowser> browser, int viewX, int viewY, int& screenX, int& screenY) override
    {
        return Override<bool>("GetScreenPoint", browser, viewX, viewY, CType(screenX), CType(screenY))
            .value_or(CefRenderHandler::GetScreenPoint(browser, viewX, viewY, screenX, screenY));
    }

    bool
    GetScreenInfo(CefRefPtr<CefBrowser> browser, CefScreenInfo& screen_info) override
    {
        return Override<bool>("GetScreenInfo", browser, &screen_info)
            .value_or(CefRenderHandler::GetScreenInfo(browser, screen_info));
    }

    void
    OnPopupShow(CefRefPtr<CefBrowser> browser, bool show) override
    {
        Override("OnPopupShow", browser, show);
    }

    void
    OnPopupSize(CefRefPtr<CefBrowser> browser, const CefRect& rect) override
    {
        Override("OnPopupSize", browser, rect);
    }

    // The BGRA pixels are only valid during the call, Python gets a memoryview of them.
    void
    OnPaint(CefRefPtr<CefBrowser> browser, PaintElementType type, const RectList& dirtyRects, const void* buffer,
            int width, int height) override
    {
        Override("OnPaint", browser, type, dirtyRects, Memory{buffer, static_cast<size_t>(width) * height * 4, true},
                 width, height);
    }

    void
    OnScrollOffsetChanged(CefRefPtr<CefBrowser> browser, double x, double y) override
    {
        Override("OnScrollOffsetChanged", browser, x, y);
    }
};

