// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "python/cefpy_stderr.h"

// A class goes after its bases and the enums it names.
#if defined(OS_WIN)
#define CEF_PLATFORM_BINDINGS(BIND) BIND(CefWin)
#else
#define CEF_PLATFORM_BINDINGS(BIND) BIND(CefLinux) BIND(CefTypesLinux)
#endif

#define CEF_BINDINGS(BIND)               \
    BIND(CefTimeWrappers)                \
    BIND(CefTypes)                       \
    BIND(CefStringWrappers)              \
    BIND(CefPtr)                         \
    BIND(CefBase)                        \
    CEF_PLATFORM_BINDINGS(BIND)          \
    BIND(CefValues)                      \
    BIND(CefSharedMemoryRegion)          \
    BIND(CefProcessMessage)              \
    BIND(CefSharedProcessMessageBuilder) \
    BIND(CefStringVisitor)               \
    BIND(CefDOM)                         \
    BIND(CefV8)                          \
    BIND(CefCookie)                      \
    BIND(CefRegistration)                \
    BIND(CefPreference)                  \
    BIND(CefRequestContext)              \
    BIND(CefCommandLine)                 \
    BIND(CefTask)                        \
    BIND(CefClosureTask)                 \
    BIND(CefThread)                      \
    BIND(CefWaitableEvent)               \
    BIND(CefParser)                      \
    BIND(CefOriginWhitelist)             \
    BIND(CefPathUtil)                    \
    BIND(CefFrame)                       \
    BIND(CefDevToolsMessageObserver)     \
    BIND(CefImage)                       \
    BIND(CefDragData)                    \
    BIND(CefBrowser)                     \
    BIND(CefDownloadItem)                \
    BIND(CefDownloadHandler)             \
    BIND(CefCallback)                    \
    BIND(CefMediaRouter)                 \
    BIND(CefRequest)                     \
    BIND(CefResponse)                    \
    BIND(CefResourceHandler)             \
    BIND(CefScheme)                      \
    BIND(CefX509Certificate)             \
    BIND(CefSSLInfo)                     \
    BIND(CefSSLStatus)                   \
    BIND(CefNavigationEntry)             \
    BIND(CefAuthCallback)                \
    BIND(CefUnresponsiveProcessCallback) \
    BIND(CefStream)                      \
    BIND(CefZipReader)                   \
    BIND(CefXmlReader)                   \
    BIND(CefResponseFilter)              \
    BIND(CefURLRequest)                  \
    BIND(CefResourceRequestHandler)      \
    BIND(CefRequestHandler)              \
    BIND(CefRequestContextHandler)       \
    BIND(CefPrintSettings)               \
    BIND(CefPrintHandler)                \
    BIND(CefServer)                      \
    BIND(CefStreamResourceHandler)       \
    BIND(CefByteReadHandler)             \
    BIND(CefResourceManager)             \
    BIND(CefMessageRouter)               \
    BIND(CefMenuModelDelegate)           \
    BIND(CefMenuModel)                   \
    BIND(CefCommandHandler)              \
    BIND(CefContextMenuHandler)          \
    BIND(CefDialogHandler)               \
    BIND(CefDragHandler)                 \
    BIND(CefFindHandler)                 \
    BIND(CefFocusHandler)                \
    BIND(CefFrameHandler)                \
    BIND(CefPermissionHandler)           \
    BIND(CefJSDialogHandler)             \
    BIND(CefKeyboardHandler)             \
    BIND(CefDisplayHandler)              \
    BIND(CefLifeSpanHandler)             \
    BIND(CefLoadHandler)                 \
    BIND(CefRenderHandler)               \
    BIND(CefRenderProcessHandler)        \
    BIND(CefAudioHandler)                \
    BIND(CefClient)                      \
    BIND(CefBrowserProcessHandler)       \
    BIND(CefVersionInfo)                 \
    BIND(CefApp)                         \
    BIND(CefDisplay)                     \
    BIND(CefLayout)                      \
    BIND(CefBoxLayout)                   \
    BIND(CefFillLayout)                  \
    BIND(CefView)                        \
    BIND(CefButton)                      \
    BIND(CefLabelButton)                 \
    BIND(CefMenuButton)                  \
    BIND(CefScrollView)                  \
    BIND(CefTextfield)                   \
    BIND(CefPanel)                       \
    BIND(CefWindow)                      \
    BIND(CefBrowserView)                 \
    BIND(CefViewDelegate)                \
    BIND(CefButtonDelegate)              \
    BIND(CefMenuButtonDelegate)          \
    BIND(CefTextfieldDelegate)           \
    BIND(CefPanelDelegate)               \
    BIND(CefWindowDelegate)              \
    BIND(CefBrowserViewDelegate)

#define DECLARE(name) void Bind##name(py::module_& m);
CEF_BINDINGS(DECLARE)
#undef DECLARE

PYBIND11_MODULE(_cef, m)
{
#define CALL(name) Bind##name(m);
    CEF_BINDINGS(CALL)
#undef CALL

    CefPyRedirectStderr(m);
}
