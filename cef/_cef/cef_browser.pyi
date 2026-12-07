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
from .cef_navigation_entry import CefNavigationEntry
from .cef_registration import CefRegistration
from .cef_request_context import CefRequestContext
from .cef_values import CefDictionaryValue
from .internal.cef_types import (
    CefBrowserSettings,
    CefKeyEvent,
    CefMouseEvent,
    CefPdfPrintSettings,
    cef_drag_operations_mask_t,
    cef_file_dialog_mode_t,
    cef_mouse_button_type_t,
    cef_paint_element_type_t,
    cef_state_t,
    cef_window_open_disposition_t,
    cef_zoom_command_t,
)
from .internal.cef_types_runtime import cef_runtime_style_t
from .internal.cef_types_wrappers import CefPoint

if sys.platform == 'win32':
    from .internal.cef_win import CefWindowInfo
elif sys.platform == 'linux':
    from .internal.cef_linux import CefWindowInfo

class CefRunFileDialogCallback:
    """
    Callback interface for CefBrowserHost::RunFileDialog. The methods of this
    class will be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnFileDialogDismissed(self, file_paths: list[str], /) -> None:
        """
        Called asynchronously after the file dialog is dismissed.
        |file_paths| will be a single value or a list of values depending on the
        dialog mode. If the selection was cancelled |file_paths| will be empty.
        """

class CefNavigationEntryVisitor:
    """
    Callback interface for CefBrowserHost::GetNavigationEntries. The methods of
    this class will be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def Visit(self, entry: CefNavigationEntry, current: bool, index: int, total: int, /) -> bool:
        """
        Method that will be executed. Do not keep a reference to |entry| outside
        of this callback. Return true to continue visiting entries or false to
        stop. |current| is true if this entry is the currently loaded navigation
        entry. |index| is the 0-based index of this entry and |total| is the total
        number of entries.
        """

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
    def OnDownloadImageFinished(
        self, image_url: str, http_status_code: int, image: CefImage | None, /
    ) -> None:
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
    FileDialogMode: TypeAlias = cef_file_dialog_mode_t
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

    def CanZoom(self, command: cef_zoom_command_t, /) -> bool:
        """
        Returns true if this browser can execute the specified zoom command. This
        method can only be called on the UI thread.
        """

    def Zoom(self, command: cef_zoom_command_t, /) -> None:
        """
        Execute a zoom command in this browser. If called on the UI thread the
        change will be applied immediately. Otherwise, the change will be applied
        asynchronously on the UI thread.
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

    def RunFileDialog(
        self,
        mode: cef_file_dialog_mode_t,
        title: str,
        default_file_path: str,
        accept_filters: list[str],
        callback: CefRunFileDialogCallback,
        /,
    ) -> None:
        """
        Call to run a file chooser dialog. Only a single file chooser dialog may
        be pending at any given time. |mode| represents the type of dialog to
        display. |title| to the title to be used for the dialog and may be empty
        to show the default title ("Open" or "Save" depending on the mode).
        |default_file_path| is the path with optional directory and/or file name
        component that will be initially selected in the dialog. |accept_filters|
        are used to restrict the selectable file types and may any combination of
        (a) valid lower-cased MIME types (e.g. "text/*" or "image/*"), (b)
        individual file extensions (e.g.
        ".txt" or ".png"), or (c) combined description and file extension
        delimited using "|" and ";" (e.g. "Image Types|.png;.gif;.jpg").
        |callback| will be executed after the dialog is dismissed or immediately
        if another dialog is already pending. The dialog will be initiated
        asynchronously on the UI thread.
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

    def PrintToPDF(
        self, path: str, settings: CefPdfPrintSettings, callback: CefPdfPrintCallback | None, /
    ) -> None:
        """
        Print the current browser contents to the PDF file specified by |path| and
        execute |callback| on completion. The caller is responsible for deleting
        |path| when done. For PDF printing to work on Linux you must implement the
        CefPrintHandler::GetPdfPaperSize method.
        """

    def Find(self, searchText: str, forward: bool, matchCase: bool, findNext: bool, /) -> None:
        """
        Search for |searchText|. |forward| indicates whether to search forward or
        backward within the page. |matchCase| indicates whether the search should
        be case-sensitive. |findNext| indicates whether this is the first request
        or a follow-up. The search will be restarted if |searchText| or
        |matchCase| change. The search will be stopped if |searchText| is empty.
        The CefFindHandler instance, if any, returned via
        CefClient::GetFindHandler will be called to report find results.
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

    def SendDevToolsMessage(self, message: Buffer, message_size: int, /) -> bool:
        """
        Send a method call message over the DevTools protocol. |message| must be a
        UTF8-encoded JSON dictionary that contains "id" (int), "method" (string)
        and "params" (dictionary, optional) values. See the DevTools protocol
        documentation at https://chromedevtools.github.io/devtools-protocol/ for
        details of supported methods and the expected "params" dictionary
        contents. |message| will be copied if necessary. This method will return
        true if called on the UI thread and the message was successfully submitted
        for validation, otherwise false. Validation will be applied asynchronously
        and any messages that fail due to formatting errors or missing parameters
        may be discarded without notification. Prefer ExecuteDevToolsMethod if a
        more structured approach to message formatting is desired.

        Every valid method call will result in an asynchronous method result or
        error message that references the sent message "id". Event messages are
        received while notifications are enabled (for example, between method
        calls for "Page.enable" and "Page.disable"). All received messages will be
        delivered to the observer(s) registered with AddDevToolsMessageObserver.
        See CefDevToolsMessageObserver::OnDevToolsMessage documentation for
        details of received message contents.

        Usage of the SendDevToolsMessage, ExecuteDevToolsMethod and
        AddDevToolsMessageObserver methods does not require an active DevTools
        front-end or remote-debugging session. Other active DevTools sessions will
        continue to function independently. However, any modification of global
        browser state by one session may not be reflected in the UI of other
        sessions.

        Communication with the DevTools front-end (when displayed) can be logged
        for development purposes by passing the
        `--devtools-protocol-log-file=<path>` command-line flag.
        """

    def ExecuteDevToolsMethod(
        self, message_id: int, method: str, params: CefDictionaryValue | None, /
    ) -> int:
        """
        Execute a method call over the DevTools protocol. This is a more
        structured version of SendDevToolsMessage. |message_id| is an incremental
        number that uniquely identifies the message (pass 0 to have the next
        number assigned automatically based on previous values). |method| is the
        method name. |params| are the method parameters, which may be empty. See
        the DevTools protocol documentation (linked above) for details of
        supported methods and the expected |params| dictionary contents. This
        method will return the assigned message ID if called on the UI thread and
        the message was successfully submitted for validation, otherwise 0. See
        the SendDevToolsMessage documentation for additional usage information.
        """

    def AddDevToolsMessageObserver(
        self, observer: CefDevToolsMessageObserver | None, /
    ) -> CefRegistration | None:
        """
        Add an observer for DevTools protocol messages (method results and
        events). The observer will remain registered until the returned
        Registration object is destroyed. See the SendDevToolsMessage
        documentation for additional usage information.
        """

    def GetNavigationEntries(
        self, visitor: CefNavigationEntryVisitor, current_only: bool, /
    ) -> None:
        """
        Retrieve a snapshot of current navigation entries as values sent to the
        specified visitor. If |current_only| is true only the current navigation
        entry will be sent, otherwise all navigation entries will be sent.
        """

    def ReplaceMisspelling(self, word: str, /) -> None:
        """
        If a misspelled word is currently selected in an editable node calling
        this method will replace it with the specified |word|.
        """

    def AddWordToDictionary(self, word: str, /) -> None:
        """
        Add the specified |word| to the spelling dictionary.
        """

    def IsWindowRenderingDisabled(self, /) -> bool:
        """
        Returns true if window rendering is disabled.
        """

    def WasResized(self, /) -> None:
        """
        Notify the browser that the widget has been resized. The browser will
        first call CefRenderHandler::GetViewRect to get the new size and then call
        CefRenderHandler::OnPaint asynchronously with the updated regions. This
        method is only used when window rendering is disabled.
        """

    def WasHidden(self, hidden: bool, /) -> None:
        """
        Notify the browser that it has been hidden or shown. Layouting and
        CefRenderHandler::OnPaint notification will stop when the browser is
        hidden. This method is only used when window rendering is disabled.
        """

    def NotifyScreenInfoChanged(self, /) -> None:
        """
        Notify the browser that screen information has changed. Updated
        information will be sent to the renderer process to configure screen size
        and position values used by CSS and JavaScript (window.deviceScaleFactor,
        window.screenX/Y, window.outerWidth/Height, etc.). For background see
        https://chromiumembedded.github.io/cef/general_usage#coordinate-systems

        This method is used with (a) windowless rendering and (b) windowed
        rendering with external (client-provided) root window.

        With windowless rendering the browser will call
        CefRenderHandler::GetScreenInfo, CefRenderHandler::GetRootScreenRect and
        CefRenderHandler::GetViewRect. This simulates moving or resizing the root
        window in the current display, moving the root window from one display to
        another, or changing the properties of the current display.

        With windowed rendering the browser will call
        CefDisplayHandler::GetRootWindowScreenRect and use the associated
        display properties.
        """

    def Invalidate(self, type: cef_paint_element_type_t, /) -> None:
        """
        Invalidate the view. The browser will call CefRenderHandler::OnPaint
        asynchronously. This method is only used when window rendering is
        disabled.
        """

    def SendExternalBeginFrame(self, /) -> None:
        """
        Issue a BeginFrame request to Chromium.  Only valid when
        CefWindowInfo::external_begin_frame_enabled is set to true.
        """

    def SendKeyEvent(self, event: CefKeyEvent, /) -> None:
        """
        Send a key event to the browser.
        """

    def SendMouseClickEvent(
        self, event: CefMouseEvent, type: cef_mouse_button_type_t, mouseUp: bool, clickCount: int, /
    ) -> None:
        """
        Send a mouse click event to the browser. The |x| and |y| coordinates are
        relative to the upper-left corner of the view.
        """

    def SendMouseMoveEvent(self, event: CefMouseEvent, mouseLeave: bool, /) -> None:
        """
        Send a mouse move event to the browser. The |x| and |y| coordinates are
        relative to the upper-left corner of the view.
        """

    def SendMouseWheelEvent(self, event: CefMouseEvent, deltaX: int, deltaY: int, /) -> None:
        """
        Send a mouse wheel event to the browser. The |x| and |y| coordinates are
        relative to the upper-left corner of the view. The |deltaX| and |deltaY|
        values represent the movement delta in the X and Y directions
        respectively. In order to scroll inside select popups with window
        rendering disabled CefRenderHandler::GetScreenPoint should be implemented
        properly.
        """

    def SendCaptureLostEvent(self, /) -> None:
        """
        Send a capture lost event to the browser.
        """

    def NotifyMoveOrResizeStarted(self, /) -> None:
        """
        Notify the browser that the window hosting it is about to be moved or
        resized. This method is only used on Windows and Linux.
        """

    def GetWindowlessFrameRate(self, /) -> int:
        """
        Returns the maximum rate in frames per second (fps) that
        CefRenderHandler::OnPaint will be called for a windowless browser. The
        actual fps may be lower if the browser cannot generate frames at the
        requested rate. The minimum value is 1 and the default value is 30. This
        method can only be called on the UI thread.
        """

    def SetWindowlessFrameRate(self, frame_rate: int, /) -> None:
        """
        Set the maximum rate in frames per second (fps) that CefRenderHandler::
        OnPaint will be called for a windowless browser. The actual fps may be
        lower if the browser cannot generate frames at the requested rate. The
        minimum value is 1 and the default value is 30. Can also be set at browser
        creation via CefBrowserSettings.windowless_frame_rate.
        """

    def ImeFinishComposingText(self, keep_selection: bool, /) -> None:
        """
        Completes the existing composition by applying the current composition
        node contents. If |keep_selection| is false the current selection, if any,
        will be discarded. See comments on ImeSetComposition for usage. This
        method is only used when window rendering is disabled.
        """

    def ImeCancelComposition(self, /) -> None:
        """
        Cancels the existing composition and discards the composition node
        contents without applying them. See comments on ImeSetComposition for
        usage.
        This method is only used when window rendering is disabled.
        """

    def DragTargetDragEnter(
        self,
        drag_data: CefDragData,
        event: CefMouseEvent,
        allowed_ops: cef_drag_operations_mask_t,
        /,
    ) -> None:
        """
        Call this method when the user drags the mouse into the web view (before
        calling DragTargetDragOver/DragTargetLeave/DragTargetDrop).
        |drag_data| should not contain file contents as this type of data is not
        allowed to be dragged into the web view. File contents can be removed
        using CefDragData::ResetFileContents (for example, if |drag_data| comes
        from CefRenderHandler::StartDragging). This method is only used when
        window rendering is disabled.
        """

    def DragTargetDragOver(
        self, event: CefMouseEvent, allowed_ops: cef_drag_operations_mask_t, /
    ) -> None:
        """
        Call this method each time the mouse is moved across the web view during
        a drag operation (after calling DragTargetDragEnter and before calling
        DragTargetDragLeave/DragTargetDrop).
        This method is only used when window rendering is disabled.
        """

    def DragTargetDragLeave(self, /) -> None:
        """
        Call this method when the user drags the mouse out of the web view (after
        calling DragTargetDragEnter).
        This method is only used when window rendering is disabled.
        """

    def DragTargetDrop(self, event: CefMouseEvent, /) -> None:
        """
        Call this method when the user completes the drag operation by dropping
        the object onto the web view (after calling DragTargetDragEnter).
        The object being dropped is |drag_data|, given as an argument to
        the previous DragTargetDragEnter call.
        This method is only used when window rendering is disabled.
        """

    def DragSourceEndedAt(self, x: int, y: int, op: cef_drag_operations_mask_t, /) -> None:
        """
        Call this method when the drag operation started by a
        CefRenderHandler::StartDragging call has ended either in a drop or
        by being cancelled. |x| and |y| are mouse coordinates relative to the
        upper-left corner of the view. If the web view is both the drag source
        and the drag target then all DragTarget* methods should be called before
        DragSource* mthods.
        This method is only used when window rendering is disabled.
        """

    def DragSourceSystemDragEnded(self, /) -> None:
        """
        Call this method when the drag operation started by a
        CefRenderHandler::StartDragging call has completed. This method may be
        called immediately without first calling DragSourceEndedAt to cancel a
        drag operation. If the web view is both the drag source and the drag
        target then all DragTarget* methods should be called before DragSource*
        mthods.
        This method is only used when window rendering is disabled.
        """

    def GetVisibleNavigationEntry(self, /) -> CefNavigationEntry | None:
        """
        Returns the current visible navigation entry for this browser. This method
        can only be called on the UI thread.
        """

    def SetAccessibilityState(self, accessibility_state: cef_state_t, /) -> None:
        """
        Set accessibility state for all frames. |accessibility_state| may be
        default, enabled or disabled. If |accessibility_state| is STATE_DEFAULT
        then accessibility will be disabled by default and the state may be
        further controlled with the "force-renderer-accessibility" and
        "disable-renderer-accessibility" command-line switches. If
        |accessibility_state| is STATE_ENABLED then accessibility will be enabled.
        If |accessibility_state| is STATE_DISABLED then accessibility will be
        completely disabled.

        For windowed browsers accessibility will be enabled in Complete mode
        (which corresponds to kAccessibilityModeComplete in Chromium). In this
        mode all platform accessibility objects will be created and managed by
        Chromium's internal implementation. The client needs only to detect the
        screen reader and call this method appropriately. For example, on macOS
        the client can handle the @"AXEnhancedUserInterface" accessibility
        attribute to detect VoiceOver state changes and on Windows the client can
        handle WM_GETOBJECT with OBJID_CLIENT to detect accessibility readers.

        For windowless browsers accessibility will be enabled in TreeOnly mode
        (which corresponds to kAccessibilityModeWebContentsOnly in Chromium). In
        this mode renderer accessibility is enabled, the full tree is computed,
        and events are passed to CefAccessibiltyHandler, but platform
        accessibility objects are not created. The client may implement platform
        accessibility objects using CefAccessibiltyHandler callbacks if desired.
        """

    def SetAudioMuted(self, mute: bool, /) -> None:
        """
        Set whether the browser's audio is muted.
        """

    def IsAudioMuted(self, /) -> bool:
        """
        Returns true if the browser's audio is muted.  This method can only be
        called on the UI thread.
        """

    def IsFullscreen(self, /) -> bool:
        """
        Returns true if the renderer is currently in browser fullscreen. This
        differs from window fullscreen in that browser fullscreen is entered using
        the JavaScript Fullscreen API and modifies CSS attributes such as the
        ::backdrop pseudo-element and :fullscreen pseudo-class. This method can
        only be called on the UI thread.
        """

    def ExitFullscreen(self, will_cause_resize: bool, /) -> None:
        """
        Requests the renderer to exit browser fullscreen. In most cases exiting
        window fullscreen should also exit browser fullscreen. With Alloy
        style this method should be called in response to a user action such as
        clicking the green traffic light button on MacOS
        (CefWindowDelegate::OnWindowFullscreenTransition callback) or pressing the
        "ESC" key (CefKeyboardHandler::OnPreKeyEvent callback). With Chrome
        style these standard exit actions are handled internally but
        new/additional user actions can use this method. Set |will_cause_resize|
        to true if exiting browser fullscreen will cause a view resize.
        """

    def CanExecuteChromeCommand(self, command_id: int, /) -> bool:
        """
        Returns true if a Chrome command is supported and enabled. Use the
        cef_id_for_command_id_name() function for version-safe mapping of command
        IDC names from cef_command_ids.h to version-specific numerical
        |command_id| values. This method can only be called on the UI thread. Only
        used with Chrome style.
        """

    def ExecuteChromeCommand(
        self, command_id: int, disposition: cef_window_open_disposition_t, /
    ) -> None:
        """
        Execute a Chrome command. Use the cef_id_for_command_id_name()
        function for version-safe mapping of command IDC names from
        cef_command_ids.h to version-specific numerical |command_id| values.
        |disposition| provides information about the intended command target. Only
        used with Chrome style.
        """

    def IsRenderProcessUnresponsive(self, /) -> bool:
        """
        Returns true if the render process associated with this browser is
        currently unresponsive as indicated by a lack of input event processing
        for at least 15 seconds. To receive associated state change notifications
        and optionally handle an unresponsive render process implement
        CefRequestHandler::OnRenderProcessUnresponsive. This method can only be
        called on the UI thread.
        """

    def GetRuntimeStyle(self, /) -> cef_runtime_style_t:
        """
        Returns the runtime style for this browser (ALLOY or CHROME). See
        cef_runtime_style_t documentation for details.
        """

    def SetAxViewportCollapse(self, enabled: bool, /) -> None:
        """
        Enable or disable CDP accessibility tree viewport collapse for this
        browser. When enabled, off-screen landmarks and headings are serialized
        as summaries and other off-screen nodes are pruned. Overrides the
        CefBrowserSettings.ax_viewport_collapse value. If called on the UI thread
        the change will be applied immediately. Otherwise, the change will be
        applied asynchronously on the UI thread.
        WARNING: This collapses the CDP accessibility tree and disables CDP
        dynamic tree updates (nodesUpdated events). The DevTools Accessibility
        panel will show an incomplete tree. Platform screen readers (NVDA, JAWS,
        VoiceOver) are unaffected - they use a separate code path.
        """
