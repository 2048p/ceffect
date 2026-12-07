// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_render_handler.h"

class CefRenderHandlerPyToCpp : public CefPyToCppRefCounted<CefRenderHandler>
{
public:
    bool
    GetRootScreenRect(CefRefPtr<CefBrowser> browser, CefRect& rect) override
    {
        return Override<bool>(
            "GetRootScreenRect",
            browser,
            CefPyOut(rect))
            .value_or(false);
    }

    void
    GetViewRect(CefRefPtr<CefBrowser> browser, CefRect& rect) override
    {
        Override("GetViewRect", browser, CefPyOut(rect));
    }

    bool
    GetScreenPoint(CefRefPtr<CefBrowser> browser,
                   int                   viewX,
                   int                   viewY,
                   int&                  screenX,
                   int&                  screenY) override
    {
        return Override<bool>(
            "GetScreenPoint",
            browser,
            viewX,
            viewY,
            CefPyOut(screenX),
            CefPyOut(screenY))
            .value_or(false);
    }

    bool
    GetScreenInfo(CefRefPtr<CefBrowser> browser,
                  CefScreenInfo&        screen_info) override
    {
        return Override<bool>(
            "GetScreenInfo",
            browser,
            CefPyOut(screen_info))
            .value_or(false);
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

    void
    OnPaint(CefRefPtr<CefBrowser> browser,
            PaintElementType      type,
            const RectList&       dirtyRects,
            const void*           buffer,
            int                   width,
            int                   height) override
    {
        Override(
            "OnPaint",
            browser,
            type,
            dirtyRects,
            CefPyMemory{buffer, static_cast<size_t>(width) * height * 4, true},
            width,
            height);
    }

    bool
    StartDragging(CefRefPtr<CefBrowser>  browser,
                  CefRefPtr<CefDragData> drag_data,
                  DragOperationsMask     allowed_ops,
                  int                    x,
                  int                    y) override
    {
        return Override<bool>(
            "StartDragging",
            browser,
            drag_data,
            allowed_ops,
            x,
            y)
            .value_or(false);
    }

    void
    UpdateDragCursor(CefRefPtr<CefBrowser> browser,
                     DragOperation         operation) override
    {
        Override("UpdateDragCursor", browser, operation);
    }

    void
    OnScrollOffsetChanged(CefRefPtr<CefBrowser> browser,
                          double                x,
                          double                y) override
    {
        Override("OnScrollOffsetChanged", browser, x, y);
    }
};

// The buffer holds width * height BGRA pixels.
static void
OnPaint(CefRenderHandler&                  self,
        CefRefPtr<CefBrowser>              browser,
        CefRenderHandler::PaintElementType type,
        const CefRenderHandler::RectList&  dirtyRects,
        CefPyBuffer<const void>            buffer,
        int                                width,
        int                                height)
{
    buffer.CheckSize(static_cast<size_t>(width) * height * 4);

    self.OnPaint(browser, type, dirtyRects, buffer, width, height);
}

void
BindCefRenderHandler(py::module_& m)
{
    py::class_<
        CefRenderHandler,
        CefRenderHandlerPyToCpp,
        CefRefPtr<CefRenderHandler>> handler(m, "CefRenderHandler");

    handler
        .def(py::init<>())
        .def("GetRootScreenRect",     &CefRenderHandler::GetRootScreenRect)
        .def("GetViewRect",           &CefRenderHandler::GetViewRect)
        .def("GetScreenPoint",        CefPyWrap(&CefRenderHandler::GetScreenPoint))
        .def("GetScreenInfo",         &CefRenderHandler::GetScreenInfo)
        .def("OnPopupShow",           &CefRenderHandler::OnPopupShow)
        .def("OnPopupSize",           &CefRenderHandler::OnPopupSize)
        .def("OnPaint",               &OnPaint)
        .def("StartDragging",         &CefRenderHandler::StartDragging)
        .def("UpdateDragCursor",      &CefRenderHandler::UpdateDragCursor)
        .def("OnScrollOffsetChanged", &CefRenderHandler::OnScrollOffsetChanged);

    handler.attr("DragOperation")      = m.attr("cef_drag_operations_mask_t");
    handler.attr("DragOperationsMask") = m.attr("cef_drag_operations_mask_t");
    handler.attr("PaintElementType")   = m.attr("cef_paint_element_type_t");
    handler.attr("RectList")           = py::module_::import("builtins")
        .attr("list")[m.attr("CefRect")];
}
