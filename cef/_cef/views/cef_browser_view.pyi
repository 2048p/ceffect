# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..cef_browser import CefBrowser
from ..cef_client import CefClient
from ..cef_request_context import CefRequestContext
from ..cef_values import CefDictionaryValue
from ..internal.cef_types import CefBrowserSettings
from ..internal.cef_types_runtime import cef_runtime_style_t
from ..views.cef_browser_view_delegate import CefBrowserViewDelegate
from ..views.cef_view import CefView

class CefBrowserView(CefView):
    """
    A View hosting a CefBrowser instance. Methods must be called on the browser
    process UI thread unless otherwise indicated.
    """

    @staticmethod
    def CreateBrowserView(
        client: CefClient | None,
        url: str,
        settings: CefBrowserSettings,
        extra_info: CefDictionaryValue | None,
        request_context: CefRequestContext | None,
        delegate: CefBrowserViewDelegate | None,
        /,
    ) -> CefBrowserView:
        """
        Create a new BrowserView. The underlying CefBrowser will not be created
        until this view is added to the views hierarchy. The optional |extra_info|
        parameter provides an opportunity to specify extra information specific
        to the created browser that will be passed to
        CefRenderProcessHandler::OnBrowserCreated() in the render process.
        """

    @staticmethod
    def GetForBrowser(browser: CefBrowser | None, /) -> CefBrowserView | None:
        """
        Returns the BrowserView associated with |browser|.
        """

    def GetBrowser(self, /) -> CefBrowser | None:
        """
        Returns the CefBrowser hosted by this BrowserView. Will return NULL if the
        browser has not yet been created or has already been destroyed.
        """

    def GetChromeToolbar(self, /) -> CefView | None:
        """
        Returns the Chrome toolbar associated with this BrowserView. Only
        supported when using Chrome style. The CefBrowserViewDelegate::
        GetChromeToolbarType() method must return a value other than
        CEF_CTT_NONE and the toolbar will not be available until after this
        BrowserView is added to a CefWindow and CefViewDelegate::OnWindowChanged()
        has been called.
        """

    def SetPreferAccelerators(self, prefer_accelerators: bool, /) -> None:
        """
        Sets whether normal priority accelerators are first forwarded to the web
        content (`keydown` event handler) or CefKeyboardHandler. Normal priority
        accelerators can be registered via CefWindow::SetAccelerator (with
        |high_priority|=false) or internally for standard accelerators supported
        by Chrome style. If |prefer_accelerators| is true then the matching
        accelerator will be triggered immediately (calling
        CefWindowDelegate::OnAccelerator or CefCommandHandler::OnChromeCommand
        respectively) and the event will not be forwarded to the web content or
        CefKeyboardHandler first. If |prefer_accelerators| is false then the
        matching accelerator will only be triggered if the event is not handled by
        web content (`keydown` event handler that calls `event.preventDefault()`)
        or by CefKeyboardHandler. The default value is false.
        """

    def GetRuntimeStyle(self, /) -> cef_runtime_style_t:
        """
        Returns the runtime style for this BrowserView (ALLOY or CHROME). See
        cef_runtime_style_t documentation for details.
        """
