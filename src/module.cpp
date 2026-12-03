#include "cef_python.h"

void BindCefTypes(py::module_& m);
void BindCefWin(py::module_& m);
void BindCefValues(py::module_& m);
void BindCefRequestContext(py::module_& m);
void BindCefCommandLine(py::module_& m);
void BindCefTask(py::module_& m);
void BindCefClosureTask(py::module_& m);
void BindCefParser(py::module_& m);
void BindCefFrame(py::module_& m);
void BindCefBrowser(py::module_& m);
void BindCefDisplayHandler(py::module_& m);
void BindCefLifeSpanHandler(py::module_& m);
void BindCefLoadHandler(py::module_& m);
void BindCefClient(py::module_& m);
void BindCefBrowserProcessHandler(py::module_& m);
void BindCefApp(py::module_& m);
void BindCefView(py::module_& m);
void BindCefPanel(py::module_& m);
void BindCefWindow(py::module_& m);
void BindCefBrowserView(py::module_& m);
void BindCefViewDelegate(py::module_& m);
void BindCefPanelDelegate(py::module_& m);
void BindCefWindowDelegate(py::module_& m);
void BindCefBrowserViewDelegate(py::module_& m);

PYBIND11_MODULE(_cef, m)
{
    BindCefTypes(m);
    BindCefWin(m);
    BindCefValues(m);
    BindCefRequestContext(m);
    BindCefCommandLine(m);
    BindCefTask(m);
    BindCefClosureTask(m);
    BindCefParser(m);
    BindCefFrame(m);
    BindCefBrowser(m);
    BindCefDisplayHandler(m);
    BindCefLifeSpanHandler(m);
    BindCefLoadHandler(m);
    BindCefClient(m);
    BindCefBrowserProcessHandler(m);
    BindCefApp(m);
    BindCefView(m);
    BindCefPanel(m);
    BindCefWindow(m);
    BindCefBrowserView(m);
    BindCefViewDelegate(m);
    BindCefPanelDelegate(m);
    BindCefWindowDelegate(m);
    BindCefBrowserViewDelegate(m);
}
