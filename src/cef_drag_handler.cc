// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_drag_handler.h"

class CefDragHandlerPyToCpp : public CefPyToCppRefCounted<CefDragHandler>
{
public:
    bool
    OnDragEnter(CefRefPtr<CefBrowser>  browser,
                CefRefPtr<CefDragData> dragData,
                DragOperationsMask     mask) override
    {
        return Override<bool>(
            "OnDragEnter",
            browser,
            dragData,
            mask)
            .value_or(false);
    }

    void
    OnDraggableRegionsChanged(CefRefPtr<CefBrowser>                  browser,
                              CefRefPtr<CefFrame>                    frame,
                              const std::vector<CefDraggableRegion>& regions) override
    {
        Override("OnDraggableRegionsChanged", browser, frame, regions);
    }
};

void
BindCefDragHandler(py::module_& m)
{
    py::class_<
        CefDragHandler,
        CefDragHandlerPyToCpp,
        CefRefPtr<CefDragHandler>> handler(m, "CefDragHandler");

    handler
        .def(py::init<>())
        .def("OnDragEnter",               &CefDragHandler::OnDragEnter)
        .def("OnDraggableRegionsChanged", &CefDragHandler::OnDraggableRegionsChanged);

    handler.attr("DragOperationsMask") = m.attr("cef_drag_operations_mask_t");
}
