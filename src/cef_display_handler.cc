// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_display_handler.h"

// The cursor's pixels are only there during the call, Python's copy lets go
// of them when it returns.
struct CefPyCursorInfo
{
    py::object
    ToPython() const
    {
        CefPyLendFieldMemory(
            info.buffer,
            static_cast<size_t>(info.size.width) * info.size.height * 4,
            true);

        return py::cast(CefCursorInfo(info));
    }

    void
    Finish(py::handle object) const
    {
        object.cast<CefCursorInfo&>().buffer = nullptr;

        if (CefPyReturnFieldMemory(info.buffer))
            CefPyThrowMemoryOutlived();
    }

    const CefCursorInfo& info;
};

class CefDisplayHandlerPyToCpp : public CefPyToCppRefCounted<CefDisplayHandler>
{
public:
    void
    OnAddressChange(CefRefPtr<CefBrowser> browser,
                    CefRefPtr<CefFrame>   frame,
                    const CefString&      url) override
    {
        Override("OnAddressChange", browser, frame, url);
    }

    void
    OnTitleChange(CefRefPtr<CefBrowser> browser,
                  const CefString&      title) override
    {
        Override("OnTitleChange", browser, title);
    }

    void
    OnFaviconURLChange(CefRefPtr<CefBrowser>         browser,
                       const std::vector<CefString>& icon_urls) override
    {
        Override("OnFaviconURLChange", browser, icon_urls);
    }

    void
    OnFullscreenModeChange(CefRefPtr<CefBrowser> browser,
                           bool                  fullscreen) override
    {
        Override("OnFullscreenModeChange", browser, fullscreen);
    }

    bool
    OnTooltip(CefRefPtr<CefBrowser> browser, CefString& text) override
    {
        return Override<bool>(
            "OnTooltip",
            browser,
            CefPyOut(text))
            .value_or(false);
    }

    void
    OnStatusMessage(CefRefPtr<CefBrowser> browser,
                    const CefString&      value) override
    {
        Override("OnStatusMessage", browser, value);
    }

    bool
    OnConsoleMessage(CefRefPtr<CefBrowser> browser,
                     cef_log_severity_t    level,
                     const CefString&      message,
                     const CefString&      source,
                     int                   line) override
    {
        return Override<bool>(
            "OnConsoleMessage",
            browser,
            level,
            message,
            source,
            line)
            .value_or(false);
    }

    bool
    OnAutoResize(CefRefPtr<CefBrowser> browser,
                 const CefSize&        new_size) override
    {
        return Override<bool>(
            "OnAutoResize",
            browser,
            new_size)
            .value_or(false);
    }

    void
    OnLoadingProgressChange(CefRefPtr<CefBrowser> browser,
                            double                progress) override
    {
        Override("OnLoadingProgressChange", browser, progress);
    }

    void
    OnMediaAccessChange(CefRefPtr<CefBrowser> browser,
                        bool                  has_video_access,
                        bool                  has_audio_access) override
    {
        Override(
            "OnMediaAccessChange",
            browser,
            has_video_access,
            has_audio_access);
    }

    bool
    OnContentsBoundsChange(CefRefPtr<CefBrowser> browser,
                           const CefRect&        new_bounds) override
    {
        return Override<bool>(
            "OnContentsBoundsChange",
            browser,
            new_bounds)
            .value_or(false);
    }

    bool
    GetRootWindowScreenRect(CefRefPtr<CefBrowser> browser,
                            CefRect&              rect) override
    {
        return Override<bool>(
            "GetRootWindowScreenRect",
            browser,
            CefPyOut(rect))
            .value_or(false);
    }

    bool
    OnCursorChange(CefRefPtr<CefBrowser> browser,
                   CefCursorHandle       cursor,
                   cef_cursor_type_t     type,
                   const CefCursorInfo&  custom_cursor_info) override
    {
        return Override<bool>(
            "OnCursorChange",
            browser,
            cursor,
            type,
            CefPyCursorInfo{custom_cursor_info})
            .value_or(false);
    }
};

void
BindCefDisplayHandler(py::module_& m)
{
    py::class_<
        CefDisplayHandler,
        CefDisplayHandlerPyToCpp,
        CefRefPtr<CefDisplayHandler>>(m, "CefDisplayHandler")
        .def(py::init<>())
        .def("OnAddressChange",         &CefDisplayHandler::OnAddressChange)
        .def("OnTitleChange",           &CefDisplayHandler::OnTitleChange)
        .def("OnFaviconURLChange",      &CefDisplayHandler::OnFaviconURLChange)
        .def("OnFullscreenModeChange",  &CefDisplayHandler::OnFullscreenModeChange)
        .def("OnTooltip",               CefPyWrap(&CefDisplayHandler::OnTooltip))
        .def("OnStatusMessage",         &CefDisplayHandler::OnStatusMessage)
        .def("OnConsoleMessage",        &CefDisplayHandler::OnConsoleMessage)
        .def("OnAutoResize",            &CefDisplayHandler::OnAutoResize)
        .def("OnLoadingProgressChange", &CefDisplayHandler::OnLoadingProgressChange)
        .def("OnMediaAccessChange",     &CefDisplayHandler::OnMediaAccessChange)
        .def("OnContentsBoundsChange",  &CefDisplayHandler::OnContentsBoundsChange)
        .def("GetRootWindowScreenRect", &CefDisplayHandler::GetRootWindowScreenRect)
        .def(
            "OnCursorChange",
            [](CefDisplayHandler&             self,
               CefRefPtr<CefBrowser>          browser,
               std::optional<CefCursorHandle> cursor,
               cef_cursor_type_t              type,
               const CefCursorInfo&           custom_cursor_info)
            {
                return self.OnCursorChange(
                    browser,
                    cursor.value_or(CefCursorHandle()),
                    type,
                    custom_cursor_info);
            });
}
