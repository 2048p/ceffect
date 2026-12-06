// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_callback.h"

class CefCompletionCallbackPyToCpp : public CefPyToCppRefCounted<CefCompletionCallback>
{
public:
    void
    OnComplete() override
    {
        Override("OnComplete");
    }
};

void
BindCefCallback(py::module_& m)
{
    py::class_<CefCallback, CefRefPtr<CefCallback>>(m, "CefCallback")
        .def("Continue", &CefCallback::Continue)
        .def("Cancel",   &CefCallback::Cancel);

    py::class_<
        CefCompletionCallback,
        CefCompletionCallbackPyToCpp,
        CefRefPtr<CefCompletionCallback>>(m, "CefCompletionCallback")
        .def(py::init<>())
        .def("OnComplete", &CefCompletionCallback::OnComplete);
}
