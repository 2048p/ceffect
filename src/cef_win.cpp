#include "cef_python.h"

#include "include/internal/cef_win.h"

void
BindCefWin(py::module_& m)
{
    CefClass<CefMainArgs>(m, "CefMainArgs")
        .def(py::init<>())
        .def(py::init([](std::uintptr_t hInstance) { return CefMainArgs(reinterpret_cast<HINSTANCE>(hInstance)); }))
        .def_handle("instance", &CefMainArgs::instance);

    CefClass<CefWindowInfo>(m, "CefWindowInfo")
        .def(py::init<>())
        .def_readwrite("ex_style",                     &CefWindowInfo::ex_style)
        .def_string   ("window_name",                  &CefWindowInfo::window_name)
        .def_readwrite("style",                        &CefWindowInfo::style)
        .def_property ("bounds",
            [](CefWindowInfo& self) -> CefRect& { return *reinterpret_cast<CefRect*>(&self.bounds); },
            [](CefWindowInfo& self, const CefRect& value) { self.bounds = value; },
            py::return_value_policy::reference_internal)
        .def_handle   ("parent_window",                &CefWindowInfo::parent_window)
        .def_handle   ("menu",                         &CefWindowInfo::menu)
        .def_readwrite("windowless_rendering_enabled", &CefWindowInfo::windowless_rendering_enabled)
        .def_readwrite("shared_texture_enabled",       &CefWindowInfo::shared_texture_enabled)
        .def_readwrite("external_begin_frame_enabled", &CefWindowInfo::external_begin_frame_enabled)
        .def_handle   ("window",                       &CefWindowInfo::window)
        .def_readwrite("runtime_style",                &CefWindowInfo::runtime_style)
        .def("SetAsChild",
            [](CefWindowInfo& self, std::optional<std::uintptr_t> parent, const CefRect& windowBounds) {
                self.SetAsChild(ToHandle<CefWindowHandle>(parent), windowBounds);
            })
        .def("SetAsPopup",
            [](CefWindowInfo& self, std::optional<std::uintptr_t> parent, const CefString& windowName) {
                self.SetAsPopup(ToHandle<CefWindowHandle>(parent), windowName);
            })
        .def("SetAsWindowless",
            [](CefWindowInfo& self, std::optional<std::uintptr_t> parent) {
                self.SetAsWindowless(ToHandle<CefWindowHandle>(parent));
            });

    m.def("CefSetOSModalLoop", &CefSetOSModalLoop);
}
