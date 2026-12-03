#include "views/cef_view_delegate.h"

#include "include/views/cef_panel_delegate.h"

void
BindCefPanelDelegate(py::module_& m)
{
    py::class_<CefPanelDelegate, PyCefViewDelegate<CefPanelDelegate>, CefViewDelegate, CefRefPtr<CefPanelDelegate>>(
        m, "CefPanelDelegate")
        .def(py::init<>());
}
