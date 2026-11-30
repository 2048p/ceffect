# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import sys
from typing import TypeAlias
from typing_extensions import Buffer
from .cef_client import CefClient
from .cef_devtools_message_observer import CefDevToolsMessageObserver
from .cef_drag_data import CefDragData
from .cef_frame import CefFrame
from .cef_image import CefImage
from .cef_registration import CefRegistration
from .cef_request_context import CefRequestContext
from .cef_values import CefDictionaryValue
from .internal.cef_types import (
    CefBrowserSettings,
    CefKeyEvent,
    CefMouseEvent,
    CefPdfPrintSettings,
    cef_drag_operations_mask_t,
    cef_mouse_button_type_t,
    cef_paint_element_type_t,
    cef_state_t,
)
from .internal.cef_types_runtime import cef_runtime_style_t
from .internal.cef_types_wrappers import CefPoint

if sys.platform == 'win32':
    from .internal.cef_win import CefWindowInfo
elif sys.platform == 'linux':
    from .internal.cef_linux import CefWindowInfo

class CefPdfPrintCallback:
    """
    Callback interface for CefBrowserHost::PrintToPDF. The methods of this class
    will be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnPdfPrintFinished(self, path: str, ok: bool, /) -> None:
        """
        Method that will be executed when the PDF printing has completed. |path|
        is the output path. |ok| will be true if the printing completed
        successfully or false otherwise.
        """

class CefDownloadImageCallback:
    """
    Callback interface for CefBrowserHost::DownloadImage. The methods of this
    class will be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnDownloadImageFinished(self, image_url: str, http_status_code: int, image: CefImage | None, /) -> None:
        """
        Method that will be executed when the image download has completed.
        |image_url| is the URL that was downloaded and |http_status_code| is the
        resulting HTTP status code. |image| is the resulting image, possibly at
        multiple scale factors, or empty if the download failed.
        """

class CefBrowser:
    """
    Class used to represent a browser. When used in the browser process the
    methods of this class may be called on any thread unless otherwise indicated
    in the comments. When used in the render process the methods of this class
    may only be called on the main thread.
    """

    def IsValid(self, /) -> bool:
        """
        True if this object is currently valid. This will return false after
        CefLifeSpanHandler::OnBeforeClose is called.
        """

    def GetHost(self, /) -> CefBrowserHost:
        """
        Returns the browser host object. This method can only be called in the
        browser process.
        """

    def CanGoBack(self, /) -> bool:
        """
        Returns true if the browser can navigate backwards.
        """

    def GoBack(self, /) -> None:
        """
        Navigate backwards.
        """

    def CanGoForward(self, /) -> bool:
        """
        Returns true if the browser can navigate forwards.
        """

    def GoForward(self, /) -> None:
        """
        Navigate forwards.
        """

    def IsLoading(self, /) -> bool:
        """
        Returns true if the browser is currently loading.
        """

    def Reload(self, /) -> None:
        """
        Reload the current page.
        """

    def ReloadIgnoreCache(self, /) -> None:
        """
        Reload the current page ignoring any cached data.
        """

    def StopLoad(self, /) -> None:
        """
        Stop loading the page.
        """

    def GetIdentifier(self, /) -> int:
        """
        Returns the globally unique identifier for this browser. This value is
        also used as the tabId for extension APIs.
        """

    def IsSame(self, that: CefBrowser | None, /) -> bool:
        """
        Returns true if this object is pointing to the same handle as |that|
        object.
        """

    def IsPopup(self, /) -> bool:
        """
        Returns true if the browser is a popup.
        """

    def HasDocument(self, /) -> bool:
        """
        Returns true if a document has been loaded in the browser.
        """

    def GetMainFrame(self, /) -> CefFrame | None:
        """
        Returns the main (top-level) frame for the browser. In the browser process
        this will return a valid object until after
        CefLifeSpanHandler::OnBeforeClose is called. In the renderer process this
        will return NULL if the main frame is hosted in a different renderer
        process (e.g. for cross-origin sub-frames). The main frame object will
        change during cross-origin navigation or re-navigation after renderer
        process termination (due to crashes, etc).
        """

    def GetFocusedFrame(self, /) -> CefFrame | None:
        """
        Returns the focused frame for the browser.
        """

    def GetFrameByIdentifier(self, identifier: str, /) -> CefFrame | None:
        """
        Returns the frame with the specified identifier, or NULL if not found.
        """

    def GetFrameByName(self, name: str, /) -> CefFrame | None:
        """
        Returns the frame with the specified name, or NULL if not found.
        """

    def GetFrameCount(self, /) -> int:
        """
        Returns the number of frames that currently exist.
        """

    def GetFrameIdentifiers(self, identifiers: list[str], /) -> None:
        """
        Returns the identifiers of all existing frames.
        """

    def GetFrameNames(self, names: list[str], /) -> None:
        """
        Returns the names of all existing frames.
        """

class CefBrowserHost:
    """
    Class used to represent the browser process aspects of a browser. The
    methods of this class can only be called in the browser process. They may be
    called on any thread in that process unless otherwise indicated in the
    comments.
    """

    DragOperationsMask: TypeAlias = cef_drag_operations_mask_t
    PaintElementType: TypeAlias = cef_paint_element_type_t
    MouseButtonType: TypeAlias = cef_mouse_button_type_t

    @staticmethod
    def CreateBrowser(
        windowInfo: CefWindowInfo,
        client: CefClient | None,
        url: str,
        settings: CefBrowserSettings,
        extra_info: CefDictionaryValue | None,
        request_context: CefRequestContext | None,
        /,
    ) -> bool:
        """
        Create a new browser using the window parameters specified by
        |windowInfo|. All values will be copied internally and the actual window
        (if any) will be created on the UI thread. If |request_context| is empty
        the global request context will be used. This method can be called on any
        browser process thread and will not block. The optional |extra_info|
        parameter provides an opportunity to specify extra information specific to
        the created browser that will be passed to
        CefRenderProcessHandler::OnBrowserCreated() in the render process.
        """

    @staticmethod
    def CreateBrowserSync(
        windowInfo: CefWindowInfo,
        client: CefClient | None,
        url: str,
        settings: CefBrowserSettings,
        extra_info: CefDictionaryValue | None,
        request_context: CefRequestContext | None,
        /,
    ) -> CefBrowser | None:
        """
        Create a new browser using the window parameters specified by
        |windowInfo|. If |request_context| is empty the global request context
        will be used. This method can only be called on the browser process UI
        thread. The optional |extra_info| parameter provides an opportunity to
        specify extra information specific to the created browser that will be
        passed to CefRenderProcessHandler::OnBrowserCreated() in the render
        process.
        """

    @staticmethod
    def GetBrowserByIdentifier(browser_id: int, /) -> CefBrowser | None:
        """
        Returns the browser (if any) with the specified identifier.
        """

    def GetBrowser(self, /) -> CefBrowser:
        """
        Returns the hosted browser object.
        """

    def CloseBrowser(self, force_close: bool, /) -> None:
        """
        Request that the browser close. Closing a browser is a multi-stage process
        that may complete either synchronously or asynchronously, and involves
        callbacks such as CefLifeSpanHandler::DoClose (Alloy style only),
        CefLifeSpanHandler::OnBeforeClose, and a top-level window close handler
        such as CefWindowDelegate::CanClose (or platform-specific equivalent). In
        some cases a close request may be delayed or canceled by the user. Using
        TryCloseBrowser() instead of CloseBrowser() is recommended for most use
        cases. See CefLifeSpanHandler::DoClose() documentation for detailed usage
        and examples.

        If |force_close| is false then JavaScript unload handlers, if any, may be
        fired and the close may be delayed or canceled by the user. If
        |force_close| is true then the user will not be prompted and the close
        will proceed immediately (possibly asynchronously). If browser close is
        delayed and not canceled the default behavior is to call the top-level
        window close handler once the browser is ready to be closed. This default
        behavior can be changed for Alloy style browsers by implementing
        CefLifeSpanHandler::DoClose(). IsReadyToBeClosed() can be used to detect
        mandatory browser close events when customizing close behavior on the
        browser process UI thread.
        """

    def TryCloseBrowser(self, /) -> bool:
        """
        Helper for closing a browser. This is similar in behavior to
        CLoseBrowser(false) but returns a boolean to reflect the immediate close
        status. Call this method from a top-level window close handler such as
        CefWindowDelegate::CanClose (or platform-specific equivalent) to request
        that the browser close, and return the result to indicate if the window
        close should proceed. Returns false if the close will be delayed
        (JavaScript unload handlers triggered but still pending) or true if the
        close will proceed immediately (possibly asynchronously). See
        CloseBrowser() documentation for additional usage information. This method
        must be called on the browser process UI thread.
        """

    def IsReadyToBeClosed(self, /) -> bool:
        """
        Returns true if the browser is ready to be closed, meaning that the close
        has already been initiated and that JavaScript unload handlers have
        already executed or should be ignored. This can be used from a top-level
        window close handler such as CefWindowDelegate::CanClose (or
        platform-specific equivalent) to distringuish between potentially
        cancelable browser close events (like the user clicking the top-level
        window close button before browser close has started) and mandatory
        browser close events (like JavaScript `window.close()` or after browser
        close has started in response to [Try]CloseBrowser()). Not completing the
        browser close for mandatory close events (when this method returns true)
        will leave the browser in a partially closed state that interferes with
        proper functioning. See CloseBrowser() documentation for additional usage
        information. This method must be called on the browser process UI thread.
        """

    def SetFocus(self, focus: bool, /) -> None:
        """
        Set whether the browser is focused.
        """

    def GetWindowHandle(self, /) -> int:
        """
        Retrieve the window handle (if any) for this browser. If this browser is
        wrapped in a CefBrowserView this method should be called on the browser
        process UI thread and it will return the handle for the top-level native
        window.
        """

    def GetOpenerWindowHandle(self, /) -> int:
        """
        Retrieve the window handle (if any) of the browser that opened this
        browser. Will return NULL for non-popup browsers or if this browser is
        wrapped in a CefBrowserView. This method can be used in combination with
        custom handling of modal windows.
        """

    def GetOpenerIdentifier(self, /) -> int:
        """
        Retrieve the unique identifier of the browser that opened this browser.
        Will return 0 for non-popup browsers.
        """

    def HasView(self, /) -> bool:
        """
        Returns true if this browser is wrapped in a CefBrowserView.
        """

    def GetClient(self, /) -> CefClient | None:
        """
        Returns the client for this browser.
        """

    def GetRequestContext(self, /) -> CefRequestContext:
        """
        Returns the request context for this browser.
        """

    def GetDefaultZoomLevel(self, /) -> float:
        """
        Get the default zoom level. This value will be 0.0 by default but can be
        configured. This method can only be called on the UI thread.
        """

    def GetZoomLevel(self, /) -> float:
        """
        Get the current zoom level. This method can only be called on the UI
        thread.
        """

    def SetZoomLevel(self, zoomLevel: float, /) -> None:
        """
        Change the zoom level to the specified value. Specify 0.0 to reset the
        zoom level to the default. If called on the UI thread the change will be
        applied immediately. Otherwise, the change will be applied asynchronously
        on the UI thread.
        """

    def StartDownload(self, url: str, /) -> None:
        """
        Download the file at |url| using CefDownloadHandler.
        """

    def DownloadImage(
        self,
        image_url: str,
        is_favicon: bool,
        max_image_size: int,
        bypass_cache: bool,
        callback: CefDownloadImageCallback,
        /,
    ) -> None:
        """
        Download |image_url| and execute |callback| on completion with the images
        received from the renderer. If |is_favicon| is true then cookies are not
        sent and not accepted during download. Images with density independent
        pixel (DIP) sizes larger than |max_image_size| are filtered out from the
        image results. Versions of the image at different scale factors may be
        downloaded up to the maximum scale factor supported by the system. If
        there are no image results <= |max_image_size| then the smallest image is
        resized to |max_image_size| and is the only result. A |max_image_size| of
        0 means unlimited. If |bypass_cache| is true then |image_url| is requested
        from the server even if it is present in the browser cache.
        """

    def Print(self, /) -> None:
        """
        Print the current browser contents.
        """

    def PrintToPDF(self, path: str, settings: CefPdfPrintSettings, callback: CefPdfPrintCallback | None, /) -> None:
        """
        Print the current browser contents to the PDF file specified by |path| and
        execute |callback| on completion. The caller is responsible for deleting
        |path| when done. For PDF printing to work on Linux you must implement the
        CefPrintHandler::GetPdfPaperSize method.
        """

    def StopFinding(self, clearSelection: bool, /) -> None:
        """
        Cancel all searches that are currently going on.
        """

    def ShowDevTools(
        self,
        windowInfo: CefWindowInfo,
        client: CefClient | None,
        settings: CefBrowserSettings,
        inspect_element_at: CefPoint,
        /,
    ) -> None:
        """
        Open developer tools (DevTools) in its own browser. The DevTools browser
        will remain associated with this browser. If the DevTools browser is
        already open then it will be focused, in which case the |windowInfo|,
        |client| and |settings| parameters will be ignored. If
        |inspect_element_at| is non-empty then the element at the specified (x,y)
        location will be inspected. The |windowInfo| parameter will be ignored if
        this browser is wrapped in a CefBrowserView.
        """

    def CloseDevTools(self, /) -> None:
        """
        Explicitly close the associated DevTools browser, if any.
        """

    def HasDevTools(self, /) -> bool:
        """
        Returns true if this browser currently has an associated DevTools browser.
        Must be called on the browser process UI thread.
        """

