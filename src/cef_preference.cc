// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_preference.h"

class CefPreferenceObserverPyToCpp : public CefPyToCppRefCounted<CefPreferenceObserver>
{
public:
    void
    OnPreferenceChanged(const CefString& name) override
    {
        Override("OnPreferenceChanged", name);
    }
};

void
BindCefPreference(py::module_& m)
{
    py::class_<
        CefPreferenceObserver,
        CefPreferenceObserverPyToCpp,
        CefRefPtr<CefPreferenceObserver>>(m, "CefPreferenceObserver")
        .def(py::init<>())
        .def("OnPreferenceChanged", &CefPreferenceObserver::OnPreferenceChanged);

    py::class_<CefPreferenceManager, CefRefPtr<CefPreferenceManager>>(m, "CefPreferenceManager")
        .def_static("GetChromeVariationsAsSwitches", CefPyWrap(&CefPreferenceManager::GetChromeVariationsAsSwitches))
        .def_static("GetChromeVariationsAsStrings",  CefPyWrap(&CefPreferenceManager::GetChromeVariationsAsStrings))
        .def_static("GetGlobalPreferenceManager",    &CefPreferenceManager::GetGlobalPreferenceManager)
        .def("HasPreference",                        &CefPreferenceManager::HasPreference)
        .def("GetPreference",                        &CefPreferenceManager::GetPreference)
        .def("GetAllPreferences",                    &CefPreferenceManager::GetAllPreferences)
        .def("CanSetPreference",                     &CefPreferenceManager::CanSetPreference)
        .def("SetPreference",                        CefPyWrap(&CefPreferenceManager::SetPreference))
        .def("AddPreferenceObserver",                &CefPreferenceManager::AddPreferenceObserver);
}
