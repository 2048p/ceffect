// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_print_handler.h"

class CefPrintHandlerPyToCpp : public CefPyToCppRefCounted<CefPrintHandler>
{
public:
    void
    OnPrintStart(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnPrintStart", browser);
    }

    void
    OnPrintSettings(CefRefPtr<CefBrowser>       browser,
                    CefRefPtr<CefPrintSettings> settings,
                    bool                        get_defaults) override
    {
        Override("OnPrintSettings", browser, settings, get_defaults);
    }

    bool
    OnPrintDialog(CefRefPtr<CefBrowser>             browser,
                  bool                              has_selection,
                  CefRefPtr<CefPrintDialogCallback> callback) override
    {
        return Override<bool>("OnPrintDialog", browser, has_selection, callback).value_or(false);
    }

    bool
    OnPrintJob(CefRefPtr<CefBrowser>          browser,
               const CefString&               document_name,
               const CefString&               pdf_file_path,
               CefRefPtr<CefPrintJobCallback> callback) override
    {
        return Override<bool>("OnPrintJob", browser, document_name, pdf_file_path, callback).value_or(false);
    }

    void
    OnPrintReset(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnPrintReset", browser);
    }

    CefSize
    GetPdfPaperSize(CefRefPtr<CefBrowser> browser, int device_units_per_inch) override
    {
        return Override<CefSize>("GetPdfPaperSize", browser, device_units_per_inch).value_or(CefSize());
    }
};

void
BindCefPrintHandler(py::module_& m)
{
    py::class_<
        CefPrintDialogCallback,
        CefRefPtr<CefPrintDialogCallback>>(m, "CefPrintDialogCallback")
        .def("Continue", &CefPrintDialogCallback::Continue)
        .def("Cancel",   &CefPrintDialogCallback::Cancel);

    py::class_<
        CefPrintJobCallback,
        CefRefPtr<CefPrintJobCallback>>(m, "CefPrintJobCallback")
        .def("Continue", &CefPrintJobCallback::Continue);

    py::class_<
        CefPrintHandler,
        CefPrintHandlerPyToCpp,
        CefRefPtr<CefPrintHandler>>(m, "CefPrintHandler")
        .def(py::init<>())
        .def("OnPrintStart",    &CefPrintHandler::OnPrintStart)
        .def("OnPrintSettings", &CefPrintHandler::OnPrintSettings)
        .def("OnPrintDialog",   &CefPrintHandler::OnPrintDialog)
        .def("OnPrintJob",      &CefPrintHandler::OnPrintJob)
        .def("OnPrintReset",    &CefPrintHandler::OnPrintReset)
        .def("GetPdfPaperSize", &CefPrintHandler::GetPdfPaperSize);
}
