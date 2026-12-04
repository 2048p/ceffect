# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import ctypes.wintypes as w
from collections.abc import Callable
from typing import Any

import cef

kernel32 = ctypes.WinDLL('kernel32')
user32 = ctypes.WinDLL('user32')
gdi32 = ctypes.WinDLL('gdi32')


def Function(dll: ctypes.WinDLL, name: str, restype: Any, *argtypes: Any) -> Callable[..., Any]:
    function = getattr(dll, name)
    function.restype, function.argtypes = restype, argtypes
    return function


WNDPROC = ctypes.WINFUNCTYPE(w.LPARAM, w.HWND, w.UINT, w.WPARAM, w.LPARAM)


class WNDCLASSEXW(ctypes.Structure):
    _fields_ = [
        ('cbSize', w.UINT),
        ('style', w.UINT),
        ('lpfnWndProc', WNDPROC),
        ('cbClsExtra', ctypes.c_int),
        ('cbWndExtra', ctypes.c_int),
        ('hInstance', w.HINSTANCE),
        ('hIcon', w.HICON),
        ('hCursor', w.HANDLE),
        ('hbrBackground', w.HBRUSH),
        ('lpszMenuName', w.LPCWSTR),
        ('lpszClassName', w.LPCWSTR),
        ('hIconSm', w.HICON),
    ]


class TRACKMOUSEEVENT(ctypes.Structure):
    _fields_ = [('cbSize', w.DWORD), ('dwFlags', w.DWORD), ('hwndTrack', w.HWND), ('dwHoverTime', w.DWORD)]


class BLENDFUNCTION(ctypes.Structure):
    _fields_ = [('BlendOp', w.BYTE), ('BlendFlags', w.BYTE), ('SourceConstantAlpha', w.BYTE), ('AlphaFormat', w.BYTE)]


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ('biSize', w.DWORD),
        ('biWidth', w.LONG),
        ('biHeight', w.LONG),
        ('biPlanes', w.WORD),
        ('biBitCount', w.WORD),
        ('biCompression', w.DWORD),
        ('biSizeImage', w.DWORD),
        ('biXPelsPerMeter', w.LONG),
        ('biYPelsPerMeter', w.LONG),
        ('biClrUsed', w.DWORD),
        ('biClrImportant', w.DWORD),
    ]


