# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .cef_dom import CefDOMVisitor
from .cef_process_message import CefProcessMessage
from .cef_request import CefRequest
from .cef_string_visitor import CefStringVisitor
from .cef_urlrequest import CefURLRequest, CefURLRequestClient
from .cef_v8 import CefV8Context
from .internal.cef_types import cef_process_id_t

class CefFrame:
    """
    Class used to represent a frame in the browser window. When used in the
    browser process the methods of this class may be called on any thread unless
    otherwise indicated in the comments. When used in the render process the
    methods of this class may only be called on the main thread.
    """

    def IsValid(self, /) -> bool:
        """
        True if this object is currently attached to a valid frame.
        """

    def Undo(self, /) -> None:
        """
        Execute undo in this frame.
        """

    def Redo(self, /) -> None:
        """
        Execute redo in this frame.
        """

    def Cut(self, /) -> None:
        """
        Execute cut in this frame.
        """

    def Copy(self, /) -> None:
        """
        Execute copy in this frame.
        """

    def Paste(self, /) -> None:
        """
        Execute paste in this frame.
        """

    def PasteAndMatchStyle(self, /) -> None:
        """
        Execute paste and match style in this frame.
        """

    def Delete(self, /) -> None:
        """
        Execute delete in this frame.
        """

    def SelectAll(self, /) -> None:
        """
        Execute select all in this frame.
        """

    def ViewSource(self, /) -> None:
        """
        Save this frame's HTML source to a temporary file and open it in the
        default text viewing application. This method can only be called from the
        browser process.
        """

    def GetSource(self, visitor: CefStringVisitor | None, /) -> None:
        """
        Retrieve this frame's HTML source as a string sent to the specified
        visitor.
        """

    def GetText(self, visitor: CefStringVisitor | None, /) -> None:
        """
        Retrieve this frame's display text as a string sent to the specified
        visitor.
        """

    def LoadRequest(self, request: CefRequest | None, /) -> None:
        """
        Load the request represented by the |request| object.

        WARNING: This method will fail with "bad IPC message" reason
        INVALID_INITIATOR_ORIGIN (213) unless you first navigate to the
        request origin using some other mechanism (LoadURL, link click, etc).
        """

    def LoadURL(self, url: str, /) -> None:
        """
        Load the specified |url|.
        """

    def ExecuteJavaScript(self, code: str, script_url: str, start_line: int, /) -> None:
        """
        Execute a string of JavaScript code in this frame. The |script_url|
        parameter is the URL where the script in question can be found, if any.
        The renderer may request this URL to show the developer the source of the
        error.  The |start_line| parameter is the base line number to use for
        error reporting.
        """

    def IsMain(self, /) -> bool:
        """
        Returns true if this is the main (top-level) frame.
        """

    def IsFocused(self, /) -> bool:
        """
        Returns true if this is the focused frame.
        """

    def GetName(self, /) -> str:
        """
        Returns the name for this frame. If the frame has an assigned name (for
        example, set via the iframe "name" attribute) then that value will be
        returned. Otherwise a unique name will be constructed based on the frame
        parent hierarchy. The main (top-level) frame will always have an empty
        name value.
        """

    def GetIdentifier(self, /) -> str:
        """
        Returns the globally unique identifier for this frame or empty if the
        underlying frame does not yet exist.
        """

    def GetParent(self, /) -> CefFrame | None:
        """
        Returns the parent of this frame or NULL if this is the main (top-level)
        frame.
        """

    def GetURL(self, /) -> str:
        """
        Returns the URL currently loaded in this frame.
        """

    def GetBrowser(self, /) -> CefBrowser:
        """
        Returns the browser that this frame belongs to.
        """

    def GetV8Context(self, /) -> CefV8Context | None:
        """
        Get the V8 context associated with the frame. This method can only be
        called from the render process.
        """

    def VisitDOM(self, visitor: CefDOMVisitor | None, /) -> None:
        """
        Visit the DOM document. This method can only be called from the render
        process.
        """

    def CreateURLRequest(
        self, request: CefRequest | None, client: CefURLRequestClient | None, /
    ) -> CefURLRequest | None:
        """
        Create a new URL request that will be treated as originating from this
        frame and the associated browser. Use CefURLRequest::Create instead if you
        do not want the request to have this association, in which case it may be
        handled differently (see documentation on that method). A request created
        with this method may only originate from the browser process, and will
        behave as follows:
          - It may be intercepted by the client via CefResourceRequestHandler or
            CefSchemeHandlerFactory.
          - POST data may only contain a single element of type PDE_TYPE_FILE or
            PDE_TYPE_BYTES.

        The |request| object will be marked as read-only after calling this
        method.
        """

    def SendProcessMessage(
        self, target_process: cef_process_id_t, message: CefProcessMessage | None, /
    ) -> None:
        """
        Send a message to the specified |target_process|. Ownership of the message
        contents will be transferred and the |message| reference will be
        invalidated. Message delivery is not guaranteed in all cases (for example,
        if the browser is closing, navigating, or if the target process crashes).
        Send an ACK message back from the target process if confirmation is
        required.
        """
