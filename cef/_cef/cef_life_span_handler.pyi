# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import sys
from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_client import CefClient
from .cef_frame import CefFrame
from .cef_values import CefDictionaryValue
from .internal.cef_ptr import CefRefPtr
from .internal.cef_types import CefBrowserSettings, CefPopupFeatures, cef_window_open_disposition_t

if sys.platform == 'win32':
    from .internal.cef_win import CefWindowInfo
elif sys.platform == 'linux':
    from .internal.cef_linux import CefWindowInfo

class CefLifeSpanHandler:
    """
    Implement this interface to handle events related to browser life span. The
    methods of this class will be called on the UI thread unless otherwise
    indicated.
    """

    WindowOpenDisposition: TypeAlias = cef_window_open_disposition_t

    def __init__(self, /) -> None: ...
    def OnBeforePopup(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        popup_id: int,
        target_url: str,
        target_frame_name: str,
        target_disposition: cef_window_open_disposition_t,
        user_gesture: bool,
        popupFeatures: CefPopupFeatures,
        windowInfo: CefWindowInfo,
        client: CefRefPtr[CefClient],
        settings: CefBrowserSettings,
        extra_info: CefRefPtr[CefDictionaryValue],
        no_javascript_access: ctypes.c_bool,
        /,
    ) -> bool:
        """
        Called on the UI thread before a new popup browser is created. The
        |browser| and |frame| values represent the source of the popup request
        (opener browser and frame). The |popup_id| value uniquely identifies the
        popup in the context of the opener browser. The |target_url| and
        |target_frame_name| values indicate where the popup browser should
        navigate and may be empty if not specified with the request. The
        |target_disposition| value indicates where the user intended to open the
        popup (e.g. current tab, new tab, etc). The |user_gesture| value will be
        true if the popup was opened via explicit user gesture (e.g. clicking a
        link) or false if the popup opened automatically (e.g. via the
        DomContentLoaded event). The |popupFeatures| structure contains additional
        information about the requested popup window. To allow creation of the
        popup browser optionally modify |windowInfo|, |client|, |settings| and
        |no_javascript_access| and return false. To cancel creation of the popup
        browser return true. The |client| and |settings| values will default to
        the source browser's values. If the |no_javascript_access| value is set to
        false the new browser will not be scriptable and may not be hosted in the
        same renderer process as the source browser. Any modifications to
        |windowInfo| will be ignored if the parent browser is wrapped in a
        CefBrowserView. The |extra_info| parameter provides an opportunity to
        specify extra information specific to the created popup browser that will
        be passed to CefRenderProcessHandler::OnBrowserCreated() in the render
        process.

        If popup browser creation succeeds then OnAfterCreated will be called for
        the new popup browser. If popup browser creation fails, and if the opener
        browser has not yet been destroyed, then OnBeforePopupAborted will be
        called for the opener browser. See OnBeforePopupAborted documentation for
        additional details.

        A default popup window is created if this method returns false without
        setting a parent window handle via CefWindowInfo (for native-hosted
        popups), or without implementing
        CefBrowserViewDelegate::OnPopupBrowserViewCreated (for Views-hosted
        popups). The default popup window type depends on the parent browser
        configuration:
        - Views-hosted parent: Creates a Views-hosted popup window.
        - Native-hosted Alloy style parent: Creates a native popup window.
        - Native-hosted Chrome style parent: Creates a Chrome UI popup window by
          default; set CefSettings.use_views_default_popup to true to instead
          create a Views-hosted popup window.
        """

    def OnBeforePopupAborted(self, browser: CefBrowser, popup_id: int, /) -> None:
        """
        Called on the UI thread if a new popup browser is aborted. This only
        occurs if the popup is allowed in OnBeforePopup and creation fails before
        OnAfterCreated is called for the new popup browser. The |browser| value is
        the source of the popup request (opener browser). The |popup_id| value
        uniquely identifies the popup in the context of the opener browser, and is
        the same value that was passed to OnBeforePopup.

        Any client state associated with pending popups should be cleared in
        OnBeforePopupAborted, OnAfterCreated of the popup browser, or
        OnBeforeClose of the opener browser. OnBeforeClose of the opener browser
        may be called before this method in cases where the opener is closing
        during popup creation, in which case CefBrowserHost::IsValid will return
        false in this method.
        """

    def OnBeforeDevToolsPopup(
        self,
        browser: CefBrowser,
        windowInfo: CefWindowInfo,
        client: CefRefPtr[CefClient],
        settings: CefBrowserSettings,
        extra_info: CefRefPtr[CefDictionaryValue],
        use_default_window: ctypes.c_bool,
        /,
    ) -> None:
        """
        Called on the UI thread before a new DevTools popup browser is created.
        The |browser| value represents the source of the popup request. Optionally
        modify |windowInfo|, |client|, |settings| and |extra_info| values. The
        |client|, |settings| and |extra_info| values will default to the source
        browser's values. Any modifications to |windowInfo| will be ignored if the
        parent browser is Views-hosted (wrapped in a CefBrowserView).

        The |extra_info| parameter provides an opportunity to specify extra
        information specific to the created popup browser that will be passed to
        CefRenderProcessHandler::OnBrowserCreated() in the render process. The
        existing |extra_info| object, if any, will be read-only but may be
        replaced with a new object.

        Views-hosted source browsers will create Views-hosted DevTools popups
        unless |use_default_window| is set to to true. DevTools popups can be
        blocked by returning true from CefCommandHandler::OnChromeCommand for
        IDC_DEV_TOOLS. Only used with Chrome style.
        """

    def OnAfterCreated(self, browser: CefBrowser, /) -> None:
        """
        Called after a new browser is created. It is now safe to begin performing
        actions with |browser|. CefFrameHandler callbacks related to initial main
        frame creation will arrive before this callback. See CefFrameHandler
        documentation for additional usage information.
        """

    def DoClose(self, browser: CefBrowser, /) -> bool:
        """
        Called when an Alloy style browser is ready to be closed, meaning that the
        close has already been initiated and that JavaScript unload handlers have
        already executed or should be ignored. This may result directly from a
        call to CefBrowserHost::[Try]CloseBrowser() or indirectly if the browser's
        top-level parent window was created by CEF and the user attempts to
        close that window (by clicking the 'X', for example). DoClose() will not
        be called if the browser's host window/view has already been destroyed
        (via parent window/view hierarchy tear-down, for example), as it is no
        longer possible to customize the close behavior at that point.

        An application should handle top-level parent window close notifications
        by calling CefBrowserHost::TryCloseBrowser() or
        CefBrowserHost::CloseBrowser(false) instead of allowing the window to
        close immediately (see the examples below). This gives CEF an opportunity
        to process JavaScript unload handlers and optionally cancel the close
        before DoClose() is called.

        When windowed rendering is enabled CEF will create an internal child
        window/view to host the browser. In that case returning false from
        DoClose() will send the standard close notification to the browser's
        top-level parent window (e.g. WM_CLOSE on Windows, performClose: on OS X,
        "delete_event" on Linux or CefWindowDelegate::CanClose() callback from
        Views).

        When windowed rendering is disabled there is no internal window/view
        and returning false from DoClose() will cause the browser object to be
        destroyed immediately.

        If the browser's top-level parent window requires a non-standard close
        notification then send that notification from DoClose() and return true.
        You are still required to complete the browser close as soon as possible
        (either by calling [Try]CloseBrowser() or by proceeding with window/view
        hierarchy tear-down), otherwise the browser will be left in a partially
        closed state that interferes with proper functioning. Top-level windows
        created on the browser process UI thread can alternately call
        CefBrowserHost::IsReadyToBeClosed() in the close handler to check close
        status instead of relying on custom DoClose() handling. See documentation
        on that method for additional details.

        The CefLifeSpanHandler::OnBeforeClose() method will be called after
        DoClose() (if DoClose() is called) and immediately before the browser
        object is destroyed. The application should only exit after
        OnBeforeClose() has been called for all existing browsers.

        The below examples describe what should happen during window close when
        the browser is parented to an application-provided top-level window.

        Example 1: Using CefBrowserHost::TryCloseBrowser(). This is recommended
        for clients using standard close handling and windows created on the
        browser process UI thread.
        1.  User clicks the window close button which sends a close notification
            to the application's top-level window.
        2.  Application's top-level window receives the close notification and
            calls TryCloseBrowser() (similar to calling CloseBrowser(false)).
            TryCloseBrowser() returns false so the client cancels the window
            close.
        3.  JavaScript 'onbeforeunload' handler executes and shows the close
            confirmation dialog (which can be overridden via
            CefJSDialogHandler::OnBeforeUnloadDialog()).
        4.  User approves the close.
        5.  JavaScript 'onunload' handler executes.
        6.  Application's DoClose() handler is called and returns false by
            default.
        7.  CEF sends a close notification to the application's top-level window
            (because DoClose() returned false).
        8.  Application's top-level window receives the close notification and
            calls TryCloseBrowser(). TryCloseBrowser() returns true so the client
            allows the window close.
        9.  Application's top-level window is destroyed, triggering destruction
            of the child browser window.
        10. Application's OnBeforeClose() handler is called and the browser object
            is destroyed.
        11. Application exits by calling CefQuitMessageLoop() if no other browsers
            exist.

        Example 2: Using CefBrowserHost::CloseBrowser(false) and implementing the
        DoClose() callback. This is recommended for clients using non-standard
        close handling or windows that were not created on the browser process UI
        thread.
        1.  User clicks the window close button which sends a close notification
            to the application's top-level window.
        2.  Application's top-level window receives the close notification and:
            A. Calls CefBrowserHost::CloseBrowser(false).
            B. Cancels the window close.
        3.  JavaScript 'onbeforeunload' handler executes and shows the close
            confirmation dialog (which can be overridden via
            CefJSDialogHandler::OnBeforeUnloadDialog()).
        4.  User approves the close.
        5.  JavaScript 'onunload' handler executes.
        6.  Application's DoClose() handler is called. Application will:
            A. Set a flag to indicate that the next top-level window close attempt
               will be allowed.
            B. Return false.
        7.  CEF sends a close notification to the application's top-level window
            (because DoClose() returned false).
        8.  Application's top-level window receives the close notification and
            allows the window to close based on the flag from #6A.
        9.  Application's top-level window is destroyed, triggering destruction
            of the child browser window.
        10. Application's OnBeforeClose() handler is called and the browser object
            is destroyed.
        11. Application exits by calling CefQuitMessageLoop() if no other browsers
            exist.
        """

    def OnBeforeClose(self, browser: CefBrowser, /) -> None:
        """
        Called just before a browser is destroyed. Release all references to the
        browser object and do not attempt to execute any methods on the browser
        object (other than IsValid, GetIdentifier or IsSame) after this callback
        returns. CefFrameHandler callbacks related to final main frame
        destruction, and OnBeforePopupAborted callbacks for any pending popups,
        will arrive after this callback and CefBrowser::IsValid will return false
        at that time. Any in-progress network requests associated with |browser|
        will be aborted when the browser is destroyed, and
        CefResourceRequestHandler callbacks related to those requests may still
        arrive on the IO thread after this callback. See CefFrameHandler and
        DoClose() documentation for additional usage information.
        """
