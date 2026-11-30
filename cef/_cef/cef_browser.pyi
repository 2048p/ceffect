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

