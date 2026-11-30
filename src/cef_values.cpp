#include "cef_python.h"

#include "include/cef_values.h"

void
BindCefValues(py::module_& m)
{
    py::class_<CefDictionaryValue, CefRefPtr<CefDictionaryValue>>(m, "CefDictionaryValue");
}
