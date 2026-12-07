# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_browser import CefBrowser
from .cef_dom import CefDOMNode
from .cef_frame import CefFrame
from .cef_load_handler import CefLoadHandler
from .cef_process_message import CefProcessMessage
from .cef_v8 import CefV8Context, CefV8Exception, CefV8StackTrace
from .cef_values import CefDictionaryValue
from .internal.cef_types import cef_navigation_type_t, cef_process_id_t

class CefRenderProcessHandler:
    """
    Class used to implement render process callbacks. The methods of this class
    will be called on the render process main thread (TID_RENDERER) unless
    otherwise indicated.
    """

    NavigationType: TypeAlias = cef_navigation_type_t
    def __init__(self, /) -> None: ...
    def OnWebKitInitialized(self, /) -> None:
        """
        Called after WebKit has been initialized.
        """

    def OnBrowserCreated(
        self, browser: CefBrowser, extra_info: CefDictionaryValue | None, /
    ) -> None:
        """
        Called after a browser has been created. When browsing cross-origin a new
        browser will be created before the old browser with the same identifier is
        destroyed. |extra_info| is an optional read-only value originating from
        CefBrowserHost::CreateBrowser(), CefBrowserHost::CreateBrowserSync(),
        CefLifeSpanHandler::OnBeforePopup() or
        CefBrowserView::CreateBrowserView().
        """

    def OnBrowserDestroyed(self, browser: CefBrowser, /) -> None:
        """
        Called before a browser is destroyed.
        """

    def GetLoadHandler(self, /) -> CefLoadHandler | None:
        """
        Return the handler for browser load status events.
        """

    def OnContextCreated(
        self, browser: CefBrowser, frame: CefFrame, context: CefV8Context, /
    ) -> None:
        """
        Called immediately after the V8 context for a frame has been created. To
        retrieve the JavaScript 'window' object use the CefV8Context::GetGlobal()
        method. V8 handles can only be accessed from the thread on which they are
        created. A task runner for posting tasks on the associated thread can be
        retrieved via the CefV8Context::GetTaskRunner() method.
        """

    def OnContextReleased(
        self, browser: CefBrowser, frame: CefFrame, context: CefV8Context, /
    ) -> None:
        """
        Called immediately before the V8 context for a frame is released. No
        references to the context should be kept after this method is called.
        """

    def OnUncaughtException(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        context: CefV8Context,
        exception: CefV8Exception,
        stackTrace: CefV8StackTrace,
        /,
    ) -> None:
        """
        Called for global uncaught exceptions in a frame. Execution of this
        callback is disabled by default. To enable set
        cef_settings_t.uncaught_exception_stack_size > 0.
        """

    def OnFocusedNodeChanged(
        self, browser: CefBrowser, frame: CefFrame | None, node: CefDOMNode | None, /
    ) -> None:
        """
        Called when a new node in the the browser gets focus. The |node| value may
        be empty if no specific node has gained focus. The node object passed to
        this method represents a snapshot of the DOM at the time this method is
        executed. DOM objects are only valid for the scope of this method. Do not
        keep references to or attempt to access any DOM objects outside the scope
        of this method.
        """

    def OnProcessMessageReceived(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        source_process: cef_process_id_t,
        message: CefProcessMessage,
        /,
    ) -> bool:
        """
        Called when a new message is received from a different process. Return
        true if the message was handled or false otherwise. It is safe to keep a
        reference to |message| outside of this callback.
        """
