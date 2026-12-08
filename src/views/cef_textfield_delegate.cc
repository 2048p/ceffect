// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "views/cef_view_delegate.h"

#include "include/views/cef_textfield.h"
#include "include/views/cef_textfield_delegate.h"

class CefTextfieldDelegatePyToCpp : public CefViewDelegatePyToCpp<CefTextfieldDelegate>
{
public:
    bool
    OnKeyEvent(CefRefPtr<CefTextfield> textfield, const CefKeyEvent& event) override
    {
        return Override<bool>("OnKeyEvent", textfield, event).value_or(false);
    }

    void
    OnAfterUserAction(CefRefPtr<CefTextfield> textfield) override
    {
        Override("OnAfterUserAction", textfield);
    }
};

void
BindCefTextfieldDelegate(py::module_& m)
{
    py::class_<
        CefTextfieldDelegate,
        CefTextfieldDelegatePyToCpp,
        CefViewDelegate,
        CefRefPtr<CefTextfieldDelegate>>(
        m, "CefTextfieldDelegate")
        .def(py::init<>())
        .def("OnKeyEvent",        &CefTextfieldDelegate::OnKeyEvent)
        .def("OnAfterUserAction", &CefTextfieldDelegate::OnAfterUserAction);
}
