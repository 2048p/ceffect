# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .cef_print_settings import CefPrintSettings
from .internal.cef_types_wrappers import CefSize

class CefPrintDialogCallback:
    """
    Callback interface for asynchronous continuation of print dialog requests.
    """

    def Continue(self, settings: CefPrintSettings, /) -> None:
        """
        Continue printing with the specified |settings|.
        """

    def Cancel(self, /) -> None:
        """
        Cancel the printing.
        """

class CefPrintJobCallback:
    """
    Callback interface for asynchronous continuation of print job requests.
    """

    def Continue(self, /) -> None:
        """
        Indicate completion of the print job.
        """

class CefPrintHandler:
    """
    Implement this interface to handle printing on Linux. Each browser will have
    only one print job in progress at a time. The methods of this class will be
    called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnPrintStart(self, browser: CefBrowser, /) -> None:
        """
        Called when printing has started for the specified |browser|. This method
        will be called before the other OnPrint*() methods and irrespective of how
        printing was initiated (e.g. CefBrowserHost::Print(), JavaScript
        window.print() or PDF extension print button).
        """

    def OnPrintSettings(self, browser: CefBrowser, settings: CefPrintSettings, get_defaults: bool, /) -> None:
        """
        Synchronize |settings| with client state. If |get_defaults| is true then
        populate |settings| with the default print settings. Do not keep a
        reference to |settings| outside of this callback.
        """

    def OnPrintDialog(self, browser: CefBrowser, has_selection: bool, callback: CefPrintDialogCallback, /) -> bool:
        """
        Show the print dialog. Execute |callback| once the dialog is dismissed.
        Return true if the dialog will be displayed or false to cancel the
        printing immediately.
        """

    def OnPrintJob(
        self, browser: CefBrowser, document_name: str, pdf_file_path: str, callback: CefPrintJobCallback, /
    ) -> bool:
        """
        Send the print job to the printer. Execute |callback| once the job is
        completed. Return true if the job will proceed or false to cancel the job
        immediately.
        """

    def OnPrintReset(self, browser: CefBrowser, /) -> None:
        """
        Reset client state related to printing.
        """

    def GetPdfPaperSize(self, browser: CefBrowser, device_units_per_inch: int, /) -> CefSize:
        """
        Return the PDF paper size in device units. Used in combination with
        CefBrowserHost::PrintToPDF().
        """
