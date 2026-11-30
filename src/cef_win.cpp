#include "cef_python.h"

#include "include/internal/cef_win.h"

void
BindCefWin(py::module_& m)
{
    CefClass<CefMainArgs>(m, "CefMainArgs")
        .def(py::init<>())
        .def(py::init([](std::uintptr_t hInstance) { return CefMainArgs(reinterpret_cast<HINSTANCE>(hInstance)); }))
        .def_handle("instance", &CefMainArgs::instance);

