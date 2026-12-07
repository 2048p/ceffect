# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing_extensions import Buffer

from .internal.cef_types import cef_uri_unescape_rule_t

def CefFormatUrlForSecurityDisplay(origin_url: str, /) -> str:
    """
    This is a convenience function for formatting a URL in a concise and human-
    friendly way to help users make security-related decisions (or in other
    circumstances when people need to distinguish sites, origins, or otherwise-
    simplified URLs from each other). Internationalized domain names (IDN) may
    be presented in Unicode if the conversion is considered safe. The returned
    value will (a) omit the path for standard schemes, excepting file and
    filesystem, and (b) omit the port if it is the default for the scheme. Do
    not use this for URLs which will be parsed or sent to other applications.
    """

def CefGetMimeType(extension: str, /) -> str:
    """
    Returns the mime type for the specified file extension or an empty string if
    unknown.
    """

def CefBase64Encode(data: Buffer, data_size: int, /) -> str:
    """
    Encodes |data| as a base64 string.
    """

def CefURIEncode(text: str, use_plus: bool, /) -> str:
    """
    Escapes characters in |text| which are unsuitable for use as a query
    parameter value. Everything except alphanumerics and -_.!~*'() will be
    converted to "%XX". If |use_plus| is true spaces will change to "+". The
    result is basically the same as encodeURIComponent in Javacript.
    """

def CefURIDecode(
    text: str, convert_to_utf8: bool, unescape_rule: cef_uri_unescape_rule_t, /
) -> str:
    """
    Unescapes |text| and returns the result. Unescaping consists of looking for
    the exact pattern "%XX" where each X is a hex digit and converting to the
    character with the numerical value of those digits (e.g. "i%20=%203%3b"
    unescapes to "i = 3;"). If |convert_to_utf8| is true this function will
    attempt to interpret the initial decoded result as UTF-8. If the result is
    convertable into UTF-8 it will be returned as converted. Otherwise the
    initial decoded result will be returned.  The |unescape_rule| parameter
    supports further customization the decoding process.
    """
