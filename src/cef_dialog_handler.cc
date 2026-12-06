// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_dialog_handler.h"

class CefDialogHandlerPyToCpp : public CefPyToCppRefCounted<CefDialogHandler>
{
public:
    bool
    OnFileDialog(CefRefPtr<CefBrowser>            browser,
                 FileDialogMode                   mode,
                 const CefString&                 title,
                 const CefString&                 default_file_path,
                 const std::vector<CefString>&    accept_filters,
                 const std::vector<CefString>&    accept_extensions,
                 const std::vector<CefString>&    accept_descriptions,
                 CefRefPtr<CefFileDialogCallback> callback) override
    {
        return Override<bool>(
            "OnFileDialog",
            browser,
            mode,
            title,
            default_file_path,
            accept_filters,
            accept_extensions,
            accept_descriptions,
            callback)
            .value_or(false);
    }
};

void
BindCefDialogHandler(py::module_& m)
{
    py::class_<
        CefFileDialogCallback,
        CefRefPtr<CefFileDialogCallback>>(m, "CefFileDialogCallback")
        .def("Continue", &CefFileDialogCallback::Continue)
        .def("Cancel",   &CefFileDialogCallback::Cancel);

    py::class_<
        CefDialogHandler,
        CefDialogHandlerPyToCpp,
        CefRefPtr<CefDialogHandler>> handler(m, "CefDialogHandler");

    handler
        .def(py::init<>())
        .def("OnFileDialog", &CefDialogHandler::OnFileDialog);

    handler.attr("FileDialogMode") = m.attr("cef_file_dialog_mode_t");
}
