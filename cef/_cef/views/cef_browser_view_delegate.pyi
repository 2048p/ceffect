# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from ..cef_browser import CefBrowser
from ..cef_client import CefClient
from ..internal.cef_types import (
    CefBrowserSettings,
    cef_chrome_toolbar_type_t,
    cef_gesture_command_t,
)
from ..internal.cef_types_runtime import cef_runtime_style_t
from ..views.cef_browser_view import CefBrowserView
from ..views.cef_view_delegate import CefViewDelegate

class CefBrowserViewDelegate(CefViewDelegate):
    """
    Implement this interface to handle BrowserView events. The methods of this
    class will be called on the browser process UI thread unless otherwise
    indicated.
    """

    ChromeToolbarType: TypeAlias = cef_chrome_toolbar_type_t

    def __init__(self, /) -> None: ...
    def OnBrowserCreated(self, browser_view: CefBrowserView, browser: CefBrowser, /) -> None:
        """
        Called when |browser| associated with |browser_view| is created. This
        method will be called after CefLifeSpanHandler::OnAfterCreated() is called
        for |browser| and before OnPopupBrowserViewCreated() is called for
        |browser|'s parent delegate if |browser| is a popup.
        """

    def OnBrowserDestroyed(self, browser_view: CefBrowserView, browser: CefBrowser, /) -> None:
        """
        Called when |browser| associated with |browser_view| is destroyed. Release
        all references to |browser| and do not attempt to execute any methods on
        |browser| after this callback returns. This method will be called before
        CefLifeSpanHandler::OnBeforeClose() is called for |browser|.
        """

    def GetDelegateForPopupBrowserView(
        self,
        browser_view: CefBrowserView,
        settings: CefBrowserSettings,
        client: CefClient | None,
        is_devtools: bool,
        /,
    ) -> CefBrowserViewDelegate | None:
        """
        Called before a new popup BrowserView is created. The popup originated
        from |browser_view|. |settings| and |client| are the values returned from
        CefLifeSpanHandler::OnBeforePopup(). |is_devtools| will be true if the
        popup will be a DevTools browser. Return the delegate that will be used
        for the new popup BrowserView.
        """

    def OnPopupBrowserViewCreated(
        self, browser_view: CefBrowserView, popup_browser_view: CefBrowserView, is_devtools: bool, /
    ) -> bool:
        """
        Called after |popup_browser_view| is created. This method will be called
        after CefLifeSpanHandler::OnAfterCreated() and OnBrowserCreated() are
        called for the new popup browser. The popup originated from
        |browser_view|. |is_devtools| will be true if the popup is a DevTools
        browser. Optionally add |popup_browser_view| to the views hierarchy
        yourself and return true. Otherwise return false and a default CefWindow
        will be created for the popup.
        """

    def GetChromeToolbarType(self, browser_view: CefBrowserView, /) -> cef_chrome_toolbar_type_t:
        """
        Returns the Chrome toolbar type that will be available via
        CefBrowserView::GetChromeToolbar(). See that method for related
        documentation.
        """

    def UseFramelessWindowForPictureInPicture(self, browser_view: CefBrowserView, /) -> bool:
        """
        Return true to create frameless windows for Document picture-in-picture
        popups. Content in frameless windows should specify draggable regions
        using "-webkit-app-region: drag" CSS.
        """

    def AllowMoveForPictureInPicture(self, browser_view: CefBrowserView, /) -> bool:
        """
        Return true to allow the use of JavaScript moveTo/By() and resizeTo/By()
        (without user activation) with Document picture-in-picture popups.
        """

    def AllowPictureInPictureWithoutUserActivation(self, browser_view: CefBrowserView, /) -> bool:
        """
        Return true to allow opening Document picture-in-picture without
        user activation. Default is false (user activation required).
        """

    def OnGestureCommand(
        self, browser_view: CefBrowserView, gesture_command: cef_gesture_command_t, /
    ) -> bool:
        """
        Called when |browser_view| receives a gesture command. Return true to
        handle (or disable) a |gesture_command| or false to propagate the gesture
        to the browser for default handling. With Chrome style these commands can
        also be handled via CefCommandHandler::OnChromeCommand.
        """

    def GetBrowserRuntimeStyle(self, /) -> cef_runtime_style_t:
        """
        Optionally change the runtime style for this BrowserView. See
        cef_runtime_style_t documentation for details.
        """
