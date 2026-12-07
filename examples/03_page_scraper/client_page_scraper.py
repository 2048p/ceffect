# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import html.parser
import json
from collections.abc import Callable

import cef


class PageParser(html.parser.HTMLParser):
    def __init__(self, base: str) -> None:
        super().__init__()

        self.base = base
        self.title = ''
        self.headings: list[str] = []
        self.links: list[str] = []
        self.inside: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ('h1', 'h2'):
            self.headings.append('')

        if tag in ('title', 'h1', 'h2'):
            self.inside = tag

            return

        if tag != 'a':
            return

        href = dict(attrs).get('href')

        if not href:
            return

        if href.startswith(('#', 'javascript:')):
            return

        self.links.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag != self.inside:
            return

        self.inside = None

    def handle_data(self, data: str) -> None:
        if not self.inside:
            return

        if self.inside == 'title':
            self.title += data

            return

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
        self.scraping = True
        self.error: str | None = None
        self.browser: cef.CefBrowser | None = None

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetLoadHandler(self) -> cef.CefLoadHandler:
        return self

    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser = browser

        self.Watch()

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
        if not frame.IsMain():
            return

        if errorCode == cef.ERR_ABORTED:
            return

        self.error = errorText

    # Called once the page and all its frames stopped loading.
    def OnLoadingStateChange(
        self, browser: cef.CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool
    ) -> None:
        if isLoading:
            return

        if not self.scraping:
            return

        frame = browser.GetMainFrame()

        if not frame:
            return

        self.scraping = False

        self.Scrape(frame)

    def Load(self) -> None:
        assert self.browser

        if self.index == len(self.urls):
            self.browser.GetHost().CloseBrowser(True)
            return

        self.scraping = True
        self.error = None

        if frame := self.browser.GetMainFrame():
            frame.LoadURL(self.urls[self.index])

        self.Watch()

    def Watch(self) -> None:
        # A page gets 20 seconds to finish loading, some never do. Stopping it
        # ends the load, what's there by then gets scraped.
        watched_index = self.index

        cef.CefPostDelayedTask(cef.TID_UI, lambda: self.Timeout(watched_index), 20 * 1000)

    def Timeout(self, index: int) -> None:
        if not self.browser:
            return

        if not self.scraping:
            return

        if self.index != index:
            return

        self.browser.StopLoad()

    def Scrape(self, frame: cef.CefFrame) -> None:
        if self.error:
            self.Print({'url': self.urls[self.index], 'error': self.error})
            return

        url = frame.GetURL()

        # Both arrive asynchronously, from the renderer.
        def OnSource(source: str) -> None:
            parser = PageParser(url)

            parser.feed(source)

            def OnText(text: str) -> None:
                self.Print(
                    {
                        'url': url,
                        'title': parser.title.strip(),
                        'headings': [
                            heading.strip() for heading in parser.headings if heading.strip()
                        ],
                        'links': len(parser.links),
                        'words': len(text.split()),
                    }
                )

            frame.GetText(StringVisitor(OnText))

        frame.GetSource(StringVisitor(OnSource))

    def Print(self, result: dict[str, object]) -> None:
        print(json.dumps(result, ensure_ascii=False), flush=True)

        self.index += 1

        self.Load()
