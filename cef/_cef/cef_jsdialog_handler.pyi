# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
from typing import TypeAlias

from .cef_browser import CefBrowser
from .internal.cef_types import cef_jsdialog_type_t

class CefJSDialogCallback:
    """
    Callback interface used for asynchronous continuation of JavaScript dialog
    requests.
    """

    def Continue(self, success: bool, user_input: str, /) -> None:
        """
        Continue the JS dialog request. Set |success| to true if the OK button was
        pressed. The |user_input| value should be specified for prompt dialogs.
        """

class CefJSDialogHandler:
    """
    Implement this interface to handle events related to JavaScript dialogs. The
    methods of this class will be called on the UI thread.
    """

    JSDialogType: TypeAlias = cef_jsdialog_type_t

    def __init__(self, /) -> None: ...
    def OnJSDialog(
        self,
        browser: CefBrowser,
        origin_url: str,
        dialog_type: cef_jsdialog_type_t,
        message_text: str,
        default_prompt_text: str,
        callback: CefJSDialogCallback,
        suppress_message: ctypes.c_bool,
        /,
    ) -> bool:
        """
        Called to run a JavaScript dialog. If |origin_url| is non-empty it can be
        passed to the CefFormatUrlForSecurityDisplay function to retrieve a secure
        and user-friendly display string. The |default_prompt_text| value will be
        specified for prompt dialogs only. Set |suppress_message| to true and
        return false to suppress the message (suppressing messages is preferable
        to immediately executing the callback as this is used to detect presumably
        malicious behavior like spamming alert messages in onbeforeunload). Set
        |suppress_message| to false and return false to use the default
        implementation (the default implementation will show one modal dialog at a
        time and suppress any additional dialog requests until the displayed
        dialog is dismissed). Return true if the application will use a custom
        dialog or if the callback has been executed immediately. Custom dialogs
        may be either modal or modeless. If a custom dialog is used the
        application must execute |callback| once the custom dialog is dismissed.
        """

    def OnBeforeUnloadDialog(
        self,
        browser: CefBrowser,
        message_text: str,
        is_reload: bool,
        callback: CefJSDialogCallback,
        /,
    ) -> bool:
        """
        Called to run a dialog asking the user if they want to leave a page.
        Return false to use the default dialog implementation. Return true if the
        application will use a custom dialog or if the callback has been executed
        immediately. Custom dialogs may be either modal or modeless. If a custom
        dialog is used the application must execute |callback| once the custom
        dialog is dismissed.
        """

    def OnResetDialogState(self, browser: CefBrowser, /) -> None:
        """
        Called to cancel any pending dialogs and reset any saved dialog state.
        Will be called due to events like page navigation irregardless of whether
        any dialogs are currently pending.
        """

    def OnDialogClosed(self, browser: CefBrowser, /) -> None:
        """
        Called when the dialog is closed.
        """
