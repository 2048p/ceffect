# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import functools
import sys

import cef
from examples.shared.client_manager import ClientManager

# This file provides functionality common to all CefClient example
# implementations.

# Platform-specific implementation.
if sys.platform == 'win32':
    from examples.shared.client_util_win import PlatformTitleChange as PlatformTitleChange
else:
    from examples.shared.client_util_linux import PlatformTitleChange as PlatformTitleChange


# Called from CefDisplayHandler methods:
def OnTitleChange(browser: cef.CefBrowser, title: str) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    browser_view = cef.CefBrowserView.GetForBrowser(browser)

    if not browser_view:
        # Set the title of the window using platform APIs.
        PlatformTitleChange(browser, title)
        return

    # Set the title of the window using the Views framework.
    window = browser_view.GetWindow()

    if not window:
        return

    window.SetTitle(title)


# Called from CefLifeSpanHandler methods:
def OnAfterCreated(browser: cef.CefBrowser) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    # Add to the list of existing browsers.
    ClientManager.GetInstance().OnAfterCreated(browser)


def DoClose(browser: cef.CefBrowser) -> bool:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    # Closing the main window requires special handling. See the DoClose()
    # documentation in the CEF header for a detailed destription of this
    # process.
    ClientManager.GetInstance().DoClose(browser)

    # Allow the close. For windowed browsers this will result in the OS close
    # event being sent.
    return False


def OnBeforeClose(browser: cef.CefBrowser) -> None:
    assert cef.CefCurrentlyOn(cef.TID_UI)

    # Remove from the list of existing browsers.
    ClientManager.GetInstance().OnBeforeClose(browser)


# Returns the contents of |request| as a string.
def DumpRequestContents(request: cef.CefRequest) -> str:
    dump_text = 'URL: ' + request.GetURL()
    dump_text += '\nMethod: ' + request.GetMethod()

    headerMap: cef.CefRequest.HeaderMap = []

    request.GetHeaderMap(headerMap)

    if headerMap:
        dump_text += '\nHeaders:'

        for header_name, header_value in headerMap:
            dump_text += '\n\t' + header_name + ': ' + header_value

    postData = request.GetPostData()

    if not postData:
        return dump_text

    elements: cef.CefPostData.ElementVector = []

    postData.GetElements(elements)

    if not elements:
        return dump_text

    dump_text += '\nPost Data:'

    for element in elements:
        if element.GetType() == cef.PDE_TYPE_FILE:
            dump_text += '\n\tFile: ' + element.GetFile()

            continue

        if element.GetType() != cef.PDE_TYPE_BYTES:
            continue

        # the element is composed of bytes
        dump_text += '\n\tBytes: '

        if element.GetBytesCount() == 0:
            dump_text += '(empty)'

            continue

        # retrieve the data.
        bytes_count = element.GetBytesCount()
        post_data_bytes = bytearray(bytes_count)

        element.GetBytes(bytes_count, post_data_bytes)

        dump_text += post_data_bytes.decode()

    return dump_text


# Returns true if use of the Views framework is enabled. Otherwise, a native
# parent window will be used.
@functools.cache
def IsViewsEnabled() -> bool:
    # Views is enabled by default, unless `--use-native` is specified.
    return not cef.CefCommandLine.GetGlobalCommandLine().HasSwitch('use-native')


# Returns true if Alloy style is enabled. Otherwise, Chrome style will be used.
@functools.cache
def IsAlloyStyleEnabled() -> bool:
    # Chrome style is enabled by default, unless `--use-alloy-style` is
    # specified.
    return cef.CefCommandLine.GetGlobalCommandLine().HasSwitch('use-alloy-style')
