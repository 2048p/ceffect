# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A desktop widget: a clock and a to-do list floating over the desktop, with
# rounded corners and a soft shadow over whatever is behind it.
#
# There is no browser window. The browser renders offscreen and hands Python
# its pixels, Python puts them on a transparent Win32 window and sends the
# browser every mouse and keyboard event that window gets.
#
# Drag it by the clock, close it with the x or Alt+F4. The pin keeps it above
# other windows.

import ctypes
import ctypes.wintypes as w
import sys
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


GetModuleHandleW = Function(kernel32, 'GetModuleHandleW', w.HMODULE, w.LPCWSTR)
RegisterClassExW = Function(user32, 'RegisterClassExW', w.ATOM, ctypes.POINTER(WNDCLASSEXW))
CreateWindowExW = Function(
    user32, 'CreateWindowExW', w.HWND, w.DWORD, w.LPCWSTR, w.LPCWSTR, w.DWORD, ctypes.c_int, ctypes.c_int,
    ctypes.c_int, ctypes.c_int, w.HWND, w.HMENU, w.HINSTANCE, w.LPVOID,
)  # fmt: skip
DefWindowProcW = Function(user32, 'DefWindowProcW', w.LPARAM, w.HWND, w.UINT, w.WPARAM, w.LPARAM)
PostMessageW = Function(user32, 'PostMessageW', w.BOOL, w.HWND, w.UINT, w.WPARAM, w.LPARAM)
ShowWindow = Function(user32, 'ShowWindow', w.BOOL, w.HWND, ctypes.c_int)
DestroyWindow = Function(user32, 'DestroyWindow', w.BOOL, w.HWND)
SetWindowPos = Function(
    user32, 'SetWindowPos', w.BOOL, w.HWND, w.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, w.UINT
)
GetDpiForWindow = Function(user32, 'GetDpiForWindow', w.UINT, w.HWND)
SystemParametersInfoW = Function(user32, 'SystemParametersInfoW', w.BOOL, w.UINT, w.UINT, w.LPVOID, w.UINT)
SetCapture = Function(user32, 'SetCapture', w.HWND, w.HWND)
ReleaseCapture = Function(user32, 'ReleaseCapture', w.BOOL)
TrackMouseEvent = Function(user32, 'TrackMouseEvent', w.BOOL, ctypes.POINTER(TRACKMOUSEEVENT))
GetCursorPos = Function(user32, 'GetCursorPos', w.BOOL, ctypes.POINTER(w.POINT))
ScreenToClient = Function(user32, 'ScreenToClient', w.BOOL, w.HWND, ctypes.POINTER(w.POINT))
ClientToScreen = Function(user32, 'ClientToScreen', w.BOOL, w.HWND, ctypes.POINTER(w.POINT))
GetKeyState = Function(user32, 'GetKeyState', w.SHORT, ctypes.c_int)
LoadCursorW = Function(user32, 'LoadCursorW', w.HANDLE, w.HINSTANCE, w.LPVOID)
SetCursor = Function(user32, 'SetCursor', w.HANDLE, w.HANDLE)
UpdateLayeredWindow = Function(
    user32, 'UpdateLayeredWindow', w.BOOL, w.HWND, w.HDC, ctypes.POINTER(w.POINT), ctypes.POINTER(w.SIZE), w.HDC,
    ctypes.POINTER(w.POINT), w.COLORREF, ctypes.POINTER(BLENDFUNCTION), w.DWORD,
)  # fmt: skip
CreateCompatibleDC = Function(gdi32, 'CreateCompatibleDC', w.HDC, w.HDC)
DeleteDC = Function(gdi32, 'DeleteDC', w.BOOL, w.HDC)
CreateDIBSection = Function(
    gdi32, 'CreateDIBSection', w.HBITMAP, w.HDC, ctypes.POINTER(BITMAPINFOHEADER), w.UINT,
    ctypes.POINTER(ctypes.c_void_p), w.HANDLE, w.DWORD,
)  # fmt: skip
SelectObject = Function(gdi32, 'SelectObject', w.HGDIOBJ, w.HDC, w.HGDIOBJ)
DeleteObject = Function(gdi32, 'DeleteObject', w.BOOL, w.HGDIOBJ)

WS_POPUP = 0x80000000
WS_EX_TOPMOST = 0x8
WS_EX_LAYERED = 0x80000
CS_DBLCLKS = 0x8
SW_SHOWNORMAL = 1
SPI_GETWORKAREA = 0x30
SWP_NOSIZE, SWP_NOMOVE, SWP_NOZORDER, SWP_NOACTIVATE = 0x1, 0x2, 0x4, 0x10
HWND_TOPMOST, HWND_NOTOPMOST = -1, -2
IDC_ARROW = 32512
TME_LEAVE = 0x2
ULW_ALPHA = 0x2
HTCLIENT, HTCAPTION = 1, 2
MK_LBUTTON, MK_RBUTTON, MK_MBUTTON = 0x1, 0x2, 0x10
VK_SHIFT, VK_CONTROL, VK_MENU, VK_CAPITAL, VK_NUMLOCK = 0x10, 0x11, 0x12, 0x14, 0x90

WM_SETFOCUS, WM_KILLFOCUS, WM_CLOSE, WM_SETCURSOR = 0x7, 0x8, 0x10, 0x20
WM_NCLBUTTONDOWN = 0xA1
WM_KEYDOWN, WM_KEYUP, WM_CHAR, WM_SYSKEYDOWN, WM_SYSKEYUP, WM_SYSCHAR = 0x100, 0x101, 0x102, 0x104, 0x105, 0x106
WM_MOUSEMOVE, WM_MOUSEWHEEL, WM_MOUSEHWHEEL, WM_MOUSELEAVE = 0x200, 0x20A, 0x20E, 0x2A3
WM_LBUTTONDOWN, WM_LBUTTONUP, WM_LBUTTONDBLCLK = 0x201, 0x202, 0x203
WM_RBUTTONDOWN, WM_RBUTTONUP, WM_RBUTTONDBLCLK = 0x204, 0x205, 0x206
WM_MBUTTONDOWN, WM_MBUTTONUP, WM_MBUTTONDBLCLK = 0x207, 0x208, 0x209
WM_CAPTURECHANGED = 0x215
WM_DPICHANGED = 0x2E0

