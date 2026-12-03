#include "views/cef_view_delegate.h"

void
BindCefViewDelegate(py::module_& m)
{
    py::class_<CefViewDelegate, PyCefViewDelegate<CefViewDelegate>, CefRefPtr<CefViewDelegate>>(m, "CefViewDelegate")
        .def(py::init<>())
        .def("GetPreferredSize",    &CefViewDelegate::GetPreferredSize)
        .def("GetMinimumSize",      &CefViewDelegate::GetMinimumSize)
        .def("GetMaximumSize",      &CefViewDelegate::GetMaximumSize)
        .def("GetHeightForWidth",   &CefViewDelegate::GetHeightForWidth)
        .def("OnParentViewChanged", &CefViewDelegate::OnParentViewChanged)
        .def("OnChildViewChanged",  &CefViewDelegate::OnChildViewChanged)
        .def("OnWindowChanged",     &CefViewDelegate::OnWindowChanged)
        .def("OnLayoutChanged",     &CefViewDelegate::OnLayoutChanged)
        .def("OnFocus",             &CefViewDelegate::OnFocus)
        .def("OnBlur",              &CefViewDelegate::OnBlur)
        .def("OnThemeChanged",      &CefViewDelegate::OnThemeChanged);
}
