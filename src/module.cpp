#include "cef_python.h"

void BindCefTypes(py::module_& m);
void BindCefWin(py::module_& m);
void BindCefValues(py::module_& m);
void BindCefRequestContext(py::module_& m);
void BindCefBrowser(py::module_& m);
void BindCefLifeSpanHandler(py::module_& m);
void BindCefClient(py::module_& m);
void BindCefBrowserProcessHandler(py::module_& m);
void BindCefApp(py::module_& m);

PYBIND11_MODULE(_cef, m)
{
    BindCefTypes(m);
    BindCefWin(m);
    BindCefValues(m);
    BindCefRequestContext(m);
    BindCefBrowser(m);
    BindCefLifeSpanHandler(m);
    BindCefClient(m);
    BindCefBrowserProcessHandler(m);
    BindCefApp(m);
}
