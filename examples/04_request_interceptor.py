# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Sits between the browser and the network, every request a page makes goes
# through Python first. Requests to ad and tracker hosts are canceled, the rest
# go out with a Global Privacy Control header, and HTML pages are rewritten while
# they stream in to carry a banner script. The window title counts what was
# blocked.
#
#     python 04_request_interceptor.py --url=https://www.bbc.com

import ctypes
import sys
import urllib.parse

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

# Requests to these hosts or their subdomains never leave the browser.
BLOCKED = {
    'doubleclick.net',
    'googlesyndication.com',
    'googletagmanager.com',
    'google-analytics.com',
    'googleadservices.com',
    'adservice.google.com',
    'amazon-adsystem.com',
    'facebook.net',
    'scorecardresearch.com',
    'hotjar.com',
    'criteo.com',
    'taboola.com',
    'outbrain.com',
    'chartbeat.com',
    'optimizely.com',
}

# Goes in every HTML page right before </head>.
BANNER = b"""<script>
addEventListener('DOMContentLoaded', () => {
  const banner = document.createElement('div');
  banner.textContent = 'This page was rewritten by Python on its way in.';
  banner.style.cssText = 'position:fixed;bottom:0;left:0;right:0;z-index:2147483647;padding:6px;' +
    'font:13px system-ui;text-align:center;background:#ffd43b;color:#000';
  document.documentElement.append(banner);
});
</script>"""


def IsBlocked(url: str) -> bool:
    host = urllib.parse.urlsplit(url).hostname or ''
    return any(host == blocked or host.endswith('.' + blocked) for blocked in BLOCKED)


def PartialMatch(data: bytes | bytearray, marker: bytes) -> int:
    # Length of the longest end of |data| that's the start of |marker|.
    for size in range(min(len(marker) - 1, len(data)), 0, -1):
        if data.endswith(marker[:size]):
            return size
    return 0


# Inserts |insert| before the first |marker| of a response, as it streams in.
class InsertFilter(cef.CefResponseFilter):
    def __init__(self, marker: bytes, insert: bytes) -> None:
        super().__init__()

        self.marker = marker
        self.insert = insert
        self.inserted = False

        # What's been filtered but didn't fit in |data_out| yet.
        self.pending = bytearray()

        # The end of the input so far, when it could be the start of |marker|.
        self.held = bytearray()

    def InitFilter(self) -> bool:
        return True

    def Filter(
        self,
        data_in: memoryview | None,
        data_in_size: int,
        data_in_read: ctypes.c_size_t,
        data_out: memoryview,
        data_out_size: int,
        data_out_written: ctypes.c_size_t,
    ) -> cef.cef_response_filter_status_t:
        if data_in is not None:
            data_in_read.value = data_in_size
            data = self.held + data_in
            self.held.clear()

            if not self.inserted and (index := data.find(self.marker)) >= 0:
                data[index:index] = self.insert
                self.inserted = True
            elif not self.inserted and (size := PartialMatch(data, self.marker)):
                # The marker may continue in the next chunk. The input doesn't say
                # when it ends, a document that ends this way loses these bytes.
                self.held = data[-size:]
                del data[-size:]

            self.pending += data

        written = min(len(self.pending), data_out_size)
        data_out[:written] = self.pending[:written]
        del self.pending[:written]
        data_out_written.value = written

        return cef.RESPONSE_FILTER_NEED_MORE_DATA if self.pending else cef.RESPONSE_FILTER_DONE


class Client(
    cef.CefClient, cef.CefDisplayHandler, cef.CefLifeSpanHandler, cef.CefRequestHandler, cef.CefResourceRequestHandler
):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefRequestHandler.__init__(self)
        cef.CefResourceRequestHandler.__init__(self)

        self.title = ''

        # Counted on the IO thread, shown on the UI thread.
        self.blocked = 0

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetRequestHandler(self) -> cef.CefRequestHandler:
        return self

    # CefDisplayHandler methods:
    def OnTitleChange(self, browser: cef.CefBrowser, title: str) -> None:
        self.title = title
        self.UpdateTitle(browser)

    def UpdateTitle(self, browser: cef.CefBrowser) -> None:
        if browser_view := cef.CefBrowserView.GetForBrowser(browser):
            if window := browser_view.GetWindow():
                window.SetTitle(f'{self.title} - {self.blocked} blocked')

    # CefLifeSpanHandler methods:
    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        cef.CefQuitMessageLoop()

