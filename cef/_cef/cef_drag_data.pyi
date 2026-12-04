# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_image import CefImage
from .cef_stream import CefStreamWriter
from .internal.cef_types_wrappers import CefPoint

class CefDragData:
    """
    Class used to represent drag data. The methods of this class may be called
    on any thread.
    """

    @staticmethod
    def Create() -> CefDragData:
        """
        Create a new CefDragData object.
        """

    def Clone(self, /) -> CefDragData:
        """
        Returns a copy of the current object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if this object is read-only.
        """

    def IsLink(self, /) -> bool:
        """
        Returns true if the drag data is a link.
        """

    def IsFragment(self, /) -> bool:
        """
        Returns true if the drag data is a text or html fragment.
        """

    def IsFile(self, /) -> bool:
        """
        Returns true if the drag data is a file.
        """

    def GetLinkURL(self, /) -> str:
        """
        Return the link URL that is being dragged.
        """

    def GetLinkTitle(self, /) -> str:
        """
        Return the title associated with the link being dragged.
        """

    def GetLinkMetadata(self, /) -> str:
        """
        Return the metadata, if any, associated with the link being dragged.
        """

    def GetFragmentText(self, /) -> str:
        """
        Return the plain text fragment that is being dragged.
        """

    def GetFragmentHtml(self, /) -> str:
        """
        Return the text/html fragment that is being dragged.
        """

    def GetFragmentBaseURL(self, /) -> str:
        """
        Return the base URL that the fragment came from. This value is used for
        resolving relative URLs and may be empty.
        """

    def GetFileName(self, /) -> str:
        """
        Return the name of the file being dragged out of the browser window.
        """

    def GetFileContents(self, writer: CefStreamWriter | None, /) -> int:
        """
        Write the contents of the file being dragged out of the web view into
        |writer|. Returns the number of bytes sent to |writer|. If |writer| is
        NULL this method will return the size of the file contents in bytes.
        Call GetFileName() to get a suggested name for the file.
        """

    def GetFileNames(self, names: list[str], /) -> bool:
        """
        Retrieve the list of file names that are being dragged into the browser
        window.
        """

    def GetFilePaths(self, paths: list[str], /) -> bool:
        """
        Retrieve the list of file paths that are being dragged into the browser
        window.
        """

    def SetLinkURL(self, url: str, /) -> None:
        """
        Set the link URL that is being dragged.
        """

    def SetLinkTitle(self, title: str, /) -> None:
        """
        Set the title associated with the link being dragged.
        """

    def SetLinkMetadata(self, data: str, /) -> None:
        """
        Set the metadata associated with the link being dragged.
        """

    def SetFragmentText(self, text: str, /) -> None:
        """
        Set the plain text fragment that is being dragged.
        """

    def SetFragmentHtml(self, html: str, /) -> None:
        """
        Set the text/html fragment that is being dragged.
        """

    def SetFragmentBaseURL(self, base_url: str, /) -> None:
        """
        Set the base URL that the fragment came from.
        """

    def ResetFileContents(self, /) -> None:
        """
        Reset the file contents. You should do this before calling
        CefBrowserHost::DragTargetDragEnter as the web view does not allow us to
        drag in this kind of data.
        """

    def AddFile(self, path: str, display_name: str, /) -> None:
        """
        Add a file that is being dragged into the webview.
        """

    def ClearFilenames(self, /) -> None:
        """
        Clear list of filenames.
        """

    def GetImage(self, /) -> CefImage | None:
        """
        Get the image representation of drag data. May return NULL if no image
        representation is available.
        """

    def GetImageHotspot(self, /) -> CefPoint:
        """
        Get the image hotspot (drag start location relative to image dimensions).
        """

    def HasImage(self, /) -> bool:
        """
        Returns true if an image representation of drag data is available.
        """
