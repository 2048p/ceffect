# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Scrapes pages after their JavaScript ran, which plain HTTP clients can't do.
# A browser that's never shown loads each URL in turn, once it's done loading the
# frame hands back its current DOM as HTML and its text, and Python prints what it
# found as one JSON line per page.
#
#     python 03_page_scraper.py https://example.com https://www.python.org

import ctypes
import html.parser
import json
import sys
from collections.abc import Callable

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

# Seconds a page gets to finish loading, some never do.
TIMEOUT = 20


class PageParser(html.parser.HTMLParser):
    def __init__(self, base: str) -> None:
        super().__init__()

        self.base = base
        self.title = ''
        self.headings: list[str] = []
        self.links: list[str] = []
        self.inside: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ('title', 'h1', 'h2'):
            self.inside = tag
            if tag != 'title':
                self.headings.append('')
        elif tag == 'a' and (href := dict(attrs).get('href')) and not href.startswith(('#', 'javascript:')):
            self.links.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag == self.inside:
            self.inside = None

    def handle_data(self, data: str) -> None:
        if self.inside == 'title':
            self.title += data
        elif self.inside:
            self.headings[-1] += data


# CefStringVisitor that hands the string to a Python callable.
class StringVisitor(cef.CefStringVisitor):
    def __init__(self, function: Callable[[str], None]) -> None:
        super().__init__()

        self.function = function

    def Visit(self, string: str) -> None:
        self.function(string)


class Client(cef.CefClient, cef.CefLifeSpanHandler, cef.CefLoadHandler):
    def __init__(self, urls: list[str]) -> None:
        cef.CefClient.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefLoadHandler.__init__(self)

        self.urls = urls
        self.index = 0
        self.scraping = False
        self.error: str | None = None
        self.browser: cef.CefBrowser | None = None

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser = browser
        self.Load()

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        self.browser = None
        cef.CefQuitMessageLoop()

    def OnLoadError(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        errorCode: cef.CefLoadHandler.ErrorCode,
        errorText: str,
        failedUrl: str,
    ) -> None:
        if frame.IsMain() and errorCode != cef.ERR_ABORTED:
            self.error = errorText

