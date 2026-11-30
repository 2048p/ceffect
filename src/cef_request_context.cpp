#include "cef_python.h"

#include "include/cef_request_context.h"

void
BindCefRequestContext(py::module_& m)
{
    py::class_<CefRequestContext, CefRefPtr<CefRequestContext>>(m, "CefRequestContext");
}
