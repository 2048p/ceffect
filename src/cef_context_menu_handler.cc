// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_context_menu_handler.h"

class CefContextMenuHandlerPyToCpp : public CefPyToCppRefCounted<CefContextMenuHandler>
{
public:
    void
    OnBeforeContextMenu(CefRefPtr<CefBrowser>           browser,
                        CefRefPtr<CefFrame>             frame,
                        CefRefPtr<CefContextMenuParams> params,
                        CefRefPtr<CefMenuModel>         model) override
    {
        Override("OnBeforeContextMenu", browser, frame, params, model);
    }

    bool
    RunContextMenu(CefRefPtr<CefBrowser>                browser,
                   CefRefPtr<CefFrame>                  frame,
                   CefRefPtr<CefContextMenuParams>      params,
                   CefRefPtr<CefMenuModel>              model,
                   CefRefPtr<CefRunContextMenuCallback> callback) override
    {
        return Override<bool>(
            "RunContextMenu",
            browser,
            frame,
            params,
            model,
            callback)
            .value_or(false);
    }

    bool
    OnContextMenuCommand(CefRefPtr<CefBrowser>           browser,
                         CefRefPtr<CefFrame>             frame,
                         CefRefPtr<CefContextMenuParams> params,
                         int                             command_id,
                         EventFlags                      event_flags) override
    {
        return Override<bool>(
            "OnContextMenuCommand",
            browser,
            frame,
            params,
            command_id,
            event_flags)
            .value_or(false);
    }

    void
    OnContextMenuDismissed(CefRefPtr<CefBrowser> browser,
                           CefRefPtr<CefFrame>   frame) override
    {
        Override("OnContextMenuDismissed", browser, frame);
    }

    bool
    RunQuickMenu(CefRefPtr<CefBrowser>              browser,
                 CefRefPtr<CefFrame>                frame,
                 const CefPoint&                    location,
                 const CefSize&                     size,
                 QuickMenuEditStateFlags            edit_state_flags,
                 CefRefPtr<CefRunQuickMenuCallback> callback) override
    {
        return Override<bool>(
            "RunQuickMenu",
            browser,
            frame,
            location,
            size,
            edit_state_flags,
            callback)
            .value_or(false);
    }

    bool
    OnQuickMenuCommand(CefRefPtr<CefBrowser> browser,
                       CefRefPtr<CefFrame>   frame,
                       int                   command_id,
                       EventFlags            event_flags) override
    {
        return Override<bool>(
            "OnQuickMenuCommand",
            browser,
            frame,
            command_id,
            event_flags)
            .value_or(false);
    }

    void
    OnQuickMenuDismissed(CefRefPtr<CefBrowser> browser,
                         CefRefPtr<CefFrame>   frame) override
    {
        Override("OnQuickMenuDismissed", browser, frame);
    }
};

void
BindCefContextMenuHandler(py::module_& m)
{
    py::class_<
        CefRunContextMenuCallback,
        CefRefPtr<CefRunContextMenuCallback>>(m, "CefRunContextMenuCallback")
        .def("Continue", &CefRunContextMenuCallback::Continue)
        .def("Cancel",   &CefRunContextMenuCallback::Cancel);

    py::class_<
        CefRunQuickMenuCallback,
        CefRefPtr<CefRunQuickMenuCallback>>(m, "CefRunQuickMenuCallback")
        .def("Continue", &CefRunQuickMenuCallback::Continue)
        .def("Cancel",   &CefRunQuickMenuCallback::Cancel);

    py::class_<
        CefContextMenuHandler,
        CefContextMenuHandlerPyToCpp,
        CefRefPtr<CefContextMenuHandler>> handler(
        m, "CefContextMenuHandler");

    handler
        .def(py::init<>())
        .def("OnBeforeContextMenu",    &CefContextMenuHandler::OnBeforeContextMenu)
        .def("RunContextMenu",         &CefContextMenuHandler::RunContextMenu)
        .def("OnContextMenuCommand",   &CefContextMenuHandler::OnContextMenuCommand)
        .def("OnContextMenuDismissed", &CefContextMenuHandler::OnContextMenuDismissed)
        .def("RunQuickMenu",           &CefContextMenuHandler::RunQuickMenu)
        .def("OnQuickMenuCommand",     &CefContextMenuHandler::OnQuickMenuCommand)
        .def("OnQuickMenuDismissed",   &CefContextMenuHandler::OnQuickMenuDismissed);

    handler.attr("EventFlags")              = m.attr("cef_event_flags_t");
    handler.attr("QuickMenuEditStateFlags") = m.attr("cef_quick_menu_edit_state_flags_t");

    py::class_<
        CefContextMenuParams,
        CefRefPtr<CefContextMenuParams>> params(m, "CefContextMenuParams");

    params
        .def("GetXCoord",                &CefContextMenuParams::GetXCoord)
        .def("GetYCoord",                &CefContextMenuParams::GetYCoord)
        .def("GetTypeFlags",             &CefContextMenuParams::GetTypeFlags)
        .def("GetLinkUrl",               &CefContextMenuParams::GetLinkUrl)
        .def("GetUnfilteredLinkUrl",     &CefContextMenuParams::GetUnfilteredLinkUrl)
        .def("GetSourceUrl",             &CefContextMenuParams::GetSourceUrl)
        .def("HasImageContents",         &CefContextMenuParams::HasImageContents)
        .def("GetTitleText",             &CefContextMenuParams::GetTitleText)
        .def("GetPageUrl",               &CefContextMenuParams::GetPageUrl)
        .def("GetFrameUrl",              &CefContextMenuParams::GetFrameUrl)
        .def("GetFrameCharset",          &CefContextMenuParams::GetFrameCharset)
        .def("GetMediaType",             &CefContextMenuParams::GetMediaType)
        .def("GetMediaStateFlags",       &CefContextMenuParams::GetMediaStateFlags)
        .def("GetSelectionText",         &CefContextMenuParams::GetSelectionText)
        .def("GetMisspelledWord",        &CefContextMenuParams::GetMisspelledWord)
        .def("GetDictionarySuggestions", CefPyWrap(&CefContextMenuParams::GetDictionarySuggestions))
        .def("IsEditable",               &CefContextMenuParams::IsEditable)
        .def("IsSpellCheckEnabled",      &CefContextMenuParams::IsSpellCheckEnabled)
        .def("GetEditStateFlags",        &CefContextMenuParams::GetEditStateFlags)
        .def("IsCustomMenu",             &CefContextMenuParams::IsCustomMenu);

    params.attr("TypeFlags")       = m.attr("cef_context_menu_type_flags_t");
    params.attr("MediaType")       = m.attr("cef_context_menu_media_type_t");
    params.attr("MediaStateFlags") = m.attr("cef_context_menu_media_state_flags_t");
    params.attr("EditStateFlags")  = m.attr("cef_context_menu_edit_state_flags_t");
}
