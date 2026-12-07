# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import urllib.parse

import cef

from .response_filter_request_interceptor import InsertFilter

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


# Goes in every HTML page right before </head>. Kept here rather than in
# resources/, a file would carry its license comment into every page.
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


class Client(
    cef.CefClient,
    cef.CefDisplayHandler,
    cef.CefLifeSpanHandler,
    cef.CefRequestHandler,
    cef.CefResourceRequestHandler,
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
        browser_view = cef.CefBrowserView.GetForBrowser(browser)

        if not browser_view:
            return

        window = browser_view.GetWindow()

        if not window:
            return

        window.SetTitle(f'{self.title} - {self.blocked} blocked')

    # CefLifeSpanHandler methods:
    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        cef.CefQuitMessageLoop()

    # CefRequestHandler methods, every request of the browser gets this client:
    def GetResourceRequestHandler(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        request: cef.CefRequest,
        is_navigation: bool,
        is_download: bool,
        request_initiator: str,
        disable_default_handling: ctypes.c_bool,
    ) -> cef.CefResourceRequestHandler:
        return self

    # CefResourceRequestHandler methods, on the IO thread:
    def OnBeforeResourceLoad(
        self,
        browser: cef.CefBrowser | None,
        frame: cef.CefFrame | None,
        request: cef.CefRequest,
        callback: cef.CefCallback,
    ) -> cef.cef_return_value_t:
        if request.GetResourceType() == cef.RT_MAIN_FRAME:
            self.blocked = 0

        if IsBlocked(request.GetURL()):
            print('blocked', request.GetURL(), flush=True)

            self.blocked += 1

            if browser:
                cef.CefPostTask(cef.TID_UI, lambda: self.UpdateTitle(browser))

            return cef.RV_CANCEL

        # Tell sites not to sell or share what they learn about the user.
        request.SetHeaderByName('Sec-GPC', '1', True)
        return cef.RV_CONTINUE

    def GetResourceResponseFilter(
        self,
        browser: cef.CefBrowser | None,
        frame: cef.CefFrame | None,
        request: cef.CefRequest,
        response: cef.CefResponse,
    ) -> cef.CefResponseFilter | None:
        if request.GetResourceType() != cef.RT_MAIN_FRAME:
            return None

        if response.GetMimeType() != 'text/html':
            return None

        return InsertFilter(b'</head>', BANNER)
