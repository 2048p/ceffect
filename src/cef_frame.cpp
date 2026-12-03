#include "cef_python.h"

#include "include/cef_browser.h"
#include "include/cef_frame.h"

void
BindCefFrame(py::module_& m)
{
    py::class_<CefFrame, CefRefPtr<CefFrame>>(m, "CefFrame")
        .def("IsValid",            &CefFrame::IsValid)
        .def("Undo",               &CefFrame::Undo)
        .def("Redo",               &CefFrame::Redo)
        .def("Cut",                &CefFrame::Cut)
        .def("Copy",               &CefFrame::Copy)
        .def("Paste",              &CefFrame::Paste)
        .def("PasteAndMatchStyle", &CefFrame::PasteAndMatchStyle)
        .def("Delete",             &CefFrame::Delete)
        .def("SelectAll",          &CefFrame::SelectAll)
        .def("ViewSource",         &CefFrame::ViewSource)
        .def("LoadURL",            &CefFrame::LoadURL)
        .def("ExecuteJavaScript",  &CefFrame::ExecuteJavaScript)
        .def("IsMain",             &CefFrame::IsMain)
        .def("IsFocused",          &CefFrame::IsFocused)
        .def("GetName",            &CefFrame::GetName)
        .def("GetIdentifier",      &CefFrame::GetIdentifier)
        .def("GetParent",          &CefFrame::GetParent)
        .def("GetURL",             &CefFrame::GetURL)
        .def("GetBrowser",         &CefFrame::GetBrowser);
}
