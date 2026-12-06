// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_client.h"
#include "include/cef_life_span_handler.h"

class CefLifeSpanHandlerPyToCpp : public CefPyToCppRefCounted<CefLifeSpanHandler>
{
public:
    bool
    OnBeforePopup(CefRefPtr<CefBrowser>          browser,
                  CefRefPtr<CefFrame>            frame,
                  int                            popup_id,
                  const CefString&               target_url,
                  const CefString&               target_frame_name,
                  WindowOpenDisposition          target_disposition,
                  bool                           user_gesture,
                  const CefPopupFeatures&        popupFeatures,
                  CefWindowInfo&                 windowInfo,
                  CefRefPtr<CefClient>&          client,
                  CefBrowserSettings&            settings,
                  CefRefPtr<CefDictionaryValue>& extra_info,
                  bool*                          no_javascript_access) override
    {
        return Override<bool>(
            "OnBeforePopup",
            browser,
            frame,
            popup_id,
            target_url,
            target_frame_name,
            target_disposition,
            user_gesture,
            popupFeatures,
            CefPyOut(windowInfo),
            CefPyOut(client),
            CefPyOut(settings),
            CefPyOut(extra_info),
            CefPyOut(*no_javascript_access))
            .value_or(false);
    }

    void
    OnBeforePopupAborted(CefRefPtr<CefBrowser> browser, int popup_id) override
    {
        Override("OnBeforePopupAborted", browser, popup_id);
    }

    void
    OnBeforeDevToolsPopup(CefRefPtr<CefBrowser>          browser,
                          CefWindowInfo&                 windowInfo,
                          CefRefPtr<CefClient>&          client,
                          CefBrowserSettings&            settings,
                          CefRefPtr<CefDictionaryValue>& extra_info,
                          bool*                          use_default_window) override
    {
        Override(
            "OnBeforeDevToolsPopup",
            browser,
            CefPyOut(windowInfo),
            CefPyOut(client),
            CefPyOut(settings),
            CefPyOut(extra_info),
            CefPyOut(*use_default_window));
    }

    void
    OnAfterCreated(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnAfterCreated", browser);
    }

    bool
    DoClose(CefRefPtr<CefBrowser> browser) override
    {
        return Override<bool>("DoClose", browser).value_or(false);
    }

    void
    OnBeforeClose(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnBeforeClose", browser);
    }
};

void
BindCefLifeSpanHandler(py::module_& m)
{
    py::class_<
        CefLifeSpanHandler,
        CefLifeSpanHandlerPyToCpp,
        CefRefPtr<CefLifeSpanHandler>> handler(
        m, "CefLifeSpanHandler");

    handler
        .def(py::init<>())
        .def("OnBeforePopup",         CefPyWrap(&CefLifeSpanHandler::OnBeforePopup))
        .def("OnBeforePopupAborted",  &CefLifeSpanHandler::OnBeforePopupAborted)
        .def("OnBeforeDevToolsPopup", CefPyWrap(&CefLifeSpanHandler::OnBeforeDevToolsPopup))
        .def("OnAfterCreated",        &CefLifeSpanHandler::OnAfterCreated)
        .def("DoClose",               &CefLifeSpanHandler::DoClose)
        .def("OnBeforeClose",         &CefLifeSpanHandler::OnBeforeClose);

    handler.attr("WindowOpenDisposition") = m.attr("cef_window_open_disposition_t");
}
