# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_browser import CefBrowser
from .internal.cef_types import cef_file_dialog_mode_t

class CefFileDialogCallback:
    """
    Callback interface for asynchronous continuation of file dialog requests.
    """

    def Continue(self, file_paths: list[str], /) -> None:
        """
        Continue the file selection. |file_paths| should be a single value or a
        list of values depending on the dialog mode. An empty |file_paths| value
        is treated the same as calling Cancel().
        """

    def Cancel(self, /) -> None:
        """
        Cancel the file selection.
        """

class CefDialogHandler:
    """
    Implement this interface to handle dialog events. The methods of this class
    will be called on the browser process UI thread.
    """

    FileDialogMode: TypeAlias = cef_file_dialog_mode_t

    def __init__(self, /) -> None: ...
    def OnFileDialog(
        self,
        browser: CefBrowser,
        mode: cef_file_dialog_mode_t,
        title: str,
        default_file_path: str,
        accept_filters: list[str],
        accept_extensions: list[str],
        accept_descriptions: list[str],
        callback: CefFileDialogCallback,
        /,
    ) -> bool:
        """
        Called to run a file chooser dialog. |mode| represents the type of dialog
        to display. |title| to the title to be used for the dialog and may be
        empty to show the default title ("Open" or "Save" depending on the mode).
        |default_file_path| is the path with optional directory and/or file name
        component that should be initially selected in the dialog.
        |accept_filters| are used to restrict the selectable file types and may be
        any combination of valid lower-cased MIME types (e.g. "text/*" or
        "image/*") and individual file extensions (e.g. ".txt" or ".png").
        |accept_extensions| provides the semicolon-delimited expansion of MIME
        types to file extensions (if known, or empty string otherwise).
        |accept_descriptions| provides the descriptions for MIME types (if known,
        or empty string otherwise). For example, the "image/*" mime type might
        have extensions ".png;.jpg;.bmp;..." and description "Image Files".
        |accept_filters|, |accept_extensions| and |accept_descriptions| will all
        be the same size. To display a custom dialog return true and execute
        |callback| either inline or at a later time. To display the default dialog
        return false. If this method returns false it may be called an additional
        time for the same dialog (both before and after MIME type expansion).
        """
