# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_client import CefClient

class CefBrowserProcessHandler:
    """
    Class used to implement browser process callbacks. The methods of this class
    will be called on the browser process main thread unless otherwise
    indicated.
    """

    def __init__(self, /) -> None: ...
    def OnContextInitialized(self, /) -> None:
        """
        Called on the browser process UI thread immediately after the CEF context
        has been initialized.
        """

    def OnScheduleMessagePumpWork(self, delay_ms: int, /) -> None:
        """
        Called from any thread when work has been scheduled for the browser
        process main (UI) thread. This callback is used in combination with
        cef_settings_t.external_message_pump and CefDoMessageLoopWork() in cases
        where the CEF message loop must be integrated into an existing application
        message loop (see additional comments and warnings on
        CefDoMessageLoopWork). This callback should schedule a
        CefDoMessageLoopWork() call to happen on the main (UI) thread. |delay_ms|
        is the requested delay in milliseconds. If |delay_ms| is <= 0 then the
        call should happen reasonably soon. If |delay_ms| is > 0 then the call
        should be scheduled to happen after the specified delay and any currently
        pending scheduled call should be cancelled.
        """

    def GetDefaultClient(self, /) -> CefClient | None:
        """
        Return the default client for use with a newly created browser window
        (CefBrowser object). If null is returned the CefBrowser will be unmanaged
        (no callbacks will be executed for that CefBrowser) and application
        shutdown will be blocked until the browser window is closed manually. This
        method is currently only used with Chrome style when creating new browser
        windows via Chrome UI.
        """
