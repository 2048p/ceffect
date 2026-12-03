# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# Scrapes pages after their JavaScript ran, which plain HTTP clients can't do.
# A browser that's never shown loads each URL in turn, once it's done loading the
# frame hands back its current DOM as HTML and its text, and Python prints what it
# found as one JSON line per page.
#
#     python 03_page_scraper.py https://www.python.org https://en.wikipedia.org/wiki/Chromium_Embedded_Framework

import ctypes
import html.parser
import json
import sys
from collections.abc import Callable

import cef

kernel32 = ctypes.WinDLL('kernel32')
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

# Pages scraped when none are given.
URLS = ['https://www.python.org', 'https://github.com/chromiumembedded/cef']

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
        if frame.IsMain() and errorCode != cef.ERR_ABORTED:
            self.error = errorText

    # Called once the page and all its frames stopped loading.
    def OnLoadingStateChange(self, browser: cef.CefBrowser, isLoading: bool, canGoBack: bool, canGoForward: bool) -> None:
        if not isLoading and self.scraping:
            self.scraping = False
            self.Scrape(browser.GetMainFrame())

    def Load(self) -> None:
        assert self.browser
        if self.index == len(self.urls):
            self.browser.GetHost().CloseBrowser(True)
            return

        self.scraping = True
        self.error = None
        self.browser.GetMainFrame().LoadURL(self.urls[self.index])
        self.Watch()

    def Watch(self) -> None:
        # Stopping it ends the load, what's there by then gets scraped.
        index = self.index
        cef.CefPostDelayedTask(cef.TID_UI, lambda: self.Timeout(index), TIMEOUT * 1000)

    def Timeout(self, index: int) -> None:
        if self.browser and self.scraping and self.index == index:
            self.browser.StopLoad()

    def Scrape(self, frame: cef.CefFrame) -> None:
        url = frame.GetURL()

        if self.error:
            self.Print({'url': self.urls[self.index], 'error': self.error})
            return

        # Both arrive asynchronously, from the renderer.
        def OnSource(source: str) -> None:
            parser = PageParser(url)
            parser.feed(source)

            def OnText(text: str) -> None:
                self.Print(
                    {
                        'url': url,
                        'title': parser.title.strip(),
                        'headings': [heading.strip() for heading in parser.headings if heading.strip()],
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


class WindowDelegate(cef.CefWindowDelegate):
    def __init__(self, browser_view: cef.CefBrowserView) -> None:
        super().__init__()

        self.browser_view: cef.CefBrowserView | None = browser_view

    # The window is created hidden and stays that way.
    def OnWindowCreated(self, window: cef.CefWindow) -> None:
        window.AddChildView(self.browser_view)

    def OnWindowDestroyed(self, window: cef.CefWindow) -> None:
        self.browser_view = None

    def GetPreferredSize(self, view: cef.CefView) -> cef.CefSize:
        # Pages lay themselves out for this size.
        return cef.CefSize(1280, 800)

    def GetInitialShowState(self, window: cef.CefWindow) -> cef.cef_show_state_t:
        return cef.CEF_SHOW_STATE_HIDDEN


class App(cef.CefApp, cef.CefBrowserProcessHandler):
    def __init__(self, urls: list[str]) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)

        self.urls = urls

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def OnContextInitialized(self) -> None:
        browser_view = cef.CefBrowserView.CreateBrowserView(
            Client(self.urls), self.urls[0], cef.CefBrowserSettings(), None, None, None
        )
        cef.CefWindow.CreateTopLevelWindow(WindowDelegate(browser_view))


def main() -> int:
    main_args = cef.CefMainArgs(kernel32.GetModuleHandleW(None))

    exit_code = cef.CefExecuteProcess(main_args, None, None)
    if exit_code >= 0:
        return exit_code

    urls = [argument for argument in sys.argv[1:] if not argument.startswith('-')] or URLS

    settings = cef.CefSettings()
    settings.no_sandbox = True

    if not cef.CefInitialize(main_args, settings, App(urls), None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
