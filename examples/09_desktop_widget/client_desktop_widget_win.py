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
    dll_function = getattr(dll, name)

    dll_function.restype, dll_function.argtypes = restype, argtypes

    return dll_function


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
    _fields_ = [
        ('cbSize', w.DWORD),
        ('dwFlags', w.DWORD),
        ('hwndTrack', w.HWND),
        ('dwHoverTime', w.DWORD),
    ]


class BLENDFUNCTION(ctypes.Structure):
    _fields_ = [
        ('BlendOp', w.BYTE),
        ('BlendFlags', w.BYTE),
        ('SourceConstantAlpha', w.BYTE),
        ('AlphaFormat', w.BYTE),
    ]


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
    user32,
    'CreateWindowExW',
    w.HWND,
    w.DWORD,
    w.LPCWSTR,
    w.LPCWSTR,
    w.DWORD,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    w.HWND,
    w.HMENU,
    w.HINSTANCE,
    w.LPVOID,
)
DefWindowProcW = Function(user32, 'DefWindowProcW', w.LPARAM, w.HWND, w.UINT, w.WPARAM, w.LPARAM)
PostMessageW = Function(user32, 'PostMessageW', w.BOOL, w.HWND, w.UINT, w.WPARAM, w.LPARAM)
ShowWindow = Function(user32, 'ShowWindow', w.BOOL, w.HWND, ctypes.c_int)
DestroyWindow = Function(user32, 'DestroyWindow', w.BOOL, w.HWND)
SetWindowPos = Function(
    user32,
    'SetWindowPos',
    w.BOOL,
    w.HWND,
    w.HWND,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    w.UINT,
)
GetDpiForWindow = Function(user32, 'GetDpiForWindow', w.UINT, w.HWND)
SystemParametersInfoW = Function(
    user32, 'SystemParametersInfoW', w.BOOL, w.UINT, w.UINT, w.LPVOID, w.UINT
)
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
    user32,
    'UpdateLayeredWindow',
    w.BOOL,
    w.HWND,
    w.HDC,
    ctypes.POINTER(w.POINT),
    ctypes.POINTER(w.SIZE),
    w.HDC,
    ctypes.POINTER(w.POINT),
    w.COLORREF,
    ctypes.POINTER(BLENDFUNCTION),
    w.DWORD,
)
CreateCompatibleDC = Function(gdi32, 'CreateCompatibleDC', w.HDC, w.HDC)
DeleteDC = Function(gdi32, 'DeleteDC', w.BOOL, w.HDC)
CreateDIBSection = Function(
    gdi32,
    'CreateDIBSection',
    w.HBITMAP,
    w.HDC,
    ctypes.POINTER(BITMAPINFOHEADER),
    w.UINT,
    ctypes.POINTER(ctypes.c_void_p),
    w.HANDLE,
    w.DWORD,
)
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
AC_SRC_OVER, AC_SRC_ALPHA = 0x0, 0x1
HTCLIENT, HTCAPTION = 1, 2
MK_LBUTTON, MK_RBUTTON, MK_MBUTTON = 0x1, 0x2, 0x10
VK_SHIFT, VK_CONTROL, VK_MENU, VK_CAPITAL, VK_NUMLOCK = 0x10, 0x11, 0x12, 0x14, 0x90

WM_SETFOCUS, WM_KILLFOCUS, WM_CLOSE, WM_SETCURSOR = 0x7, 0x8, 0x10, 0x20
WM_NCLBUTTONDOWN = 0xA1
WM_KEYDOWN, WM_KEYUP, WM_CHAR, WM_SYSKEYDOWN, WM_SYSKEYUP, WM_SYSCHAR = (
    0x100,
    0x101,
    0x102,
    0x104,
    0x105,
    0x106,
)
WM_MOUSEMOVE, WM_MOUSEWHEEL, WM_MOUSEHWHEEL, WM_MOUSELEAVE = 0x200, 0x20A, 0x20E, 0x2A3
WM_LBUTTONDOWN, WM_LBUTTONUP, WM_LBUTTONDBLCLK = 0x201, 0x202, 0x203
WM_RBUTTONDOWN, WM_RBUTTONUP, WM_RBUTTONDBLCLK = 0x204, 0x205, 0x206
WM_MBUTTONDOWN, WM_MBUTTONUP, WM_MBUTTONDBLCLK = 0x207, 0x208, 0x209
WM_CAPTURECHANGED = 0x215
WM_DPICHANGED = 0x2E0

# Message: (button, mouse up, click count).
kButtons = {
    WM_LBUTTONDOWN: (cef.MBT_LEFT, False, 1),
    WM_LBUTTONDBLCLK: (cef.MBT_LEFT, False, 2),
    WM_LBUTTONUP: (cef.MBT_LEFT, True, 0),
    WM_RBUTTONDOWN: (cef.MBT_RIGHT, False, 1),
    WM_RBUTTONDBLCLK: (cef.MBT_RIGHT, False, 2),
    WM_RBUTTONUP: (cef.MBT_RIGHT, True, 0),
    WM_MBUTTONDOWN: (cef.MBT_MIDDLE, False, 1),
    WM_MBUTTONDBLCLK: (cef.MBT_MIDDLE, False, 2),
    WM_MBUTTONUP: (cef.MBT_MIDDLE, True, 0),
}

kKeys = {
    WM_KEYDOWN: cef.KEYEVENT_RAWKEYDOWN,
    WM_SYSKEYDOWN: cef.KEYEVENT_RAWKEYDOWN,
    WM_KEYUP: cef.KEYEVENT_KEYUP,
    WM_SYSKEYUP: cef.KEYEVENT_KEYUP,
    WM_CHAR: cef.KEYEVENT_CHAR,
    WM_SYSCHAR: cef.KEYEVENT_CHAR,
}

# Size of the page in DIPs, the window is this times the monitor scale.
kWidth, kHeight = 340, 460
kMargin = 24


def LowWord(value: int) -> int:
    return ctypes.c_short(value & 0xFFFF).value


def HighWord(value: int) -> int:
    return ctypes.c_short(value >> 16 & 0xFFFF).value


def Modifiers(buttons: int = 0) -> int:
    modifiers = 0

    for key, flag in (
        (VK_SHIFT, cef.EVENTFLAG_SHIFT_DOWN),
        (VK_CONTROL, cef.EVENTFLAG_CONTROL_DOWN),
        (VK_MENU, cef.EVENTFLAG_ALT_DOWN),
    ):
        if not GetKeyState(key) & 0x8000:
            continue

        modifiers |= flag

    for key, flag in (
        (VK_CAPITAL, cef.EVENTFLAG_CAPS_LOCK_ON),
        (VK_NUMLOCK, cef.EVENTFLAG_NUM_LOCK_ON),
    ):
        if not GetKeyState(key) & 1:
            continue

        modifiers |= flag

    for button, flag in (
        (MK_LBUTTON, cef.EVENTFLAG_LEFT_MOUSE_BUTTON),
        (MK_RBUTTON, cef.EVENTFLAG_RIGHT_MOUSE_BUTTON),
        (MK_MBUTTON, cef.EVENTFLAG_MIDDLE_MOUSE_BUTTON),
    ):
        if not buttons & button:
            continue

        modifiers |= flag

    return modifiers


class Widget(cef.CefClient, cef.CefLifeSpanHandler, cef.CefDisplayHandler, cef.CefRenderHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefRenderHandler.__init__(self)

        self.browser: cef.CefBrowser | None = None
        self.cursor = LoadCursorW(None, IDC_ARROW)
        self.tracking_mouse = False
        self.click_count = 1

        # The pixels go into a bitmap selected into this DC, the layered window shows it.
        self.dc = CreateCompatibleDC(None)
        self.bitmap = None
        self.pixels = memoryview(b'')
        self.blend = BLENDFUNCTION(AC_SRC_OVER, 0, 255, AC_SRC_ALPHA)

        # Windows calls it as long as the window lives, it has to stay referenced.
        self.window_procedure = WNDPROC(self.WindowProcedure)
        module_instance = GetModuleHandleW(None)
        window_class = WNDCLASSEXW(
            ctypes.sizeof(WNDCLASSEXW),
            CS_DBLCLKS,
            self.window_procedure,
            0,
            0,
            module_instance,
            None,
            self.cursor,
        )

        window_class.lpszClassName = 'CefDesktopWidget'

        RegisterClassExW(ctypes.byref(window_class))

        self.hwnd = CreateWindowExW(
            WS_EX_LAYERED | WS_EX_TOPMOST,
            'CefDesktopWidget',
            'Widget',
            WS_POPUP,
            0,
            0,
            0,
            0,
            None,
            None,
            module_instance,
            None,
        )
        self.scale = GetDpiForWindow(self.hwnd) / 96

        # Top right corner of the desktop.
        work_area = w.RECT()

        SystemParametersInfoW(SPI_GETWORKAREA, 0, ctypes.byref(work_area), 0)
        SetWindowPos(
            self.hwnd,
            None,
            work_area.right - round((kWidth + kMargin) * self.scale),
            work_area.top + round(kMargin * self.scale),
            0,
            0,
            SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE,
        )
        ShowWindow(self.hwnd, SW_SHOWNORMAL)

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetRenderHandler(self) -> cef.CefRenderHandler:
        return self

    def MouseEvent(self, x: int, y: int, buttons: int) -> cef.CefMouseEvent:
        # The window has physical pixels, the browser wants DIPs.
        mouse_event = cef.CefMouseEvent()

        mouse_event.x = round(x / self.scale)
        mouse_event.y = round(y / self.scale)
        mouse_event.modifiers = Modifiers(buttons)

        return mouse_event

    def WindowProcedure(self, hwnd: int, message: int, wParam: int, lParam: int) -> int:
        if not self.browser:
            return DefWindowProcW(hwnd, message, wParam, lParam)

        host = self.browser.GetHost()

        if not host:
            return DefWindowProcW(hwnd, message, wParam, lParam)

        if message in kButtons:
            button, mouse_up, click_count = kButtons[message]

            if mouse_up:
                ReleaseCapture()
            else:
                SetCapture(hwnd)

                self.click_count = click_count

            host.SendMouseClickEvent(
                self.MouseEvent(LowWord(lParam), HighWord(lParam), wParam),
                button,
                mouse_up,
                self.click_count,
            )
            return 0

        if message == WM_MOUSEMOVE:
            if not self.tracking_mouse:
                self.tracking_mouse = TrackMouseEvent(
                    ctypes.byref(
                        TRACKMOUSEEVENT(ctypes.sizeof(TRACKMOUSEEVENT), TME_LEAVE, hwnd, 0)
                    )
                )

            host.SendMouseMoveEvent(
                self.MouseEvent(LowWord(lParam), HighWord(lParam), wParam), False
            )
            return 0

        if message == WM_MOUSELEAVE:
            self.tracking_mouse = False
            cursor_point = w.POINT()

            GetCursorPos(ctypes.byref(cursor_point))
            ScreenToClient(hwnd, ctypes.byref(cursor_point))
            host.SendMouseMoveEvent(self.MouseEvent(cursor_point.x, cursor_point.y, 0), True)
            return 0

        if message in (WM_MOUSEWHEEL, WM_MOUSEHWHEEL):
            # Wheel events come with screen coordinates.
            wheel_point = w.POINT(LowWord(lParam), HighWord(lParam))

            ScreenToClient(hwnd, ctypes.byref(wheel_point))

            wheel_delta = HighWord(wParam)
            wheel_event = self.MouseEvent(wheel_point.x, wheel_point.y, LowWord(wParam))

            if message == WM_MOUSEWHEEL:
                host.SendMouseWheelEvent(wheel_event, 0, wheel_delta)
                return 0

            host.SendMouseWheelEvent(wheel_event, wheel_delta, 0)
            return 0

        if message == WM_CAPTURECHANGED:
            host.SendCaptureLostEvent()
            return 0

        if message in kKeys:
            key_event = cef.CefKeyEvent()

            key_event.type = kKeys[message]
            key_event.windows_key_code = wParam
            # The top bit of lParam is set on key ups, C++ would wrap it into the int the same way.
            key_event.native_key_code = ctypes.c_int(lParam).value
            key_event.is_system_key = message in (WM_SYSKEYDOWN, WM_SYSKEYUP, WM_SYSCHAR)
            key_event.modifiers = Modifiers()

            host.SendKeyEvent(key_event)

            # Windows still turns Alt+F4 into WM_CLOSE.
            if message == WM_SYSKEYDOWN:
                return DefWindowProcW(hwnd, message, wParam, lParam)

            return 0

        if message in (WM_SETFOCUS, WM_KILLFOCUS):
            host.SetFocus(message == WM_SETFOCUS)
            return 0

        if message == WM_SETCURSOR and LowWord(lParam) == HTCLIENT:
            SetCursor(self.cursor)
            return 1

        if message == WM_DPICHANGED:
            # Moved to a monitor with another scale, Windows suggests where the window goes.
            self.scale = LowWord(wParam) / 96
            suggested_rect = w.RECT.from_address(lParam)

            SetWindowPos(
                hwnd,
                None,
                suggested_rect.left,
                suggested_rect.top,
                0,
                0,
                SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE,
            )
            host.NotifyScreenInfoChanged()
            return 0

        if message == WM_CLOSE:
            host.CloseBrowser(False)
            return 0

        return DefWindowProcW(hwnd, message, wParam, lParam)

    # Commands from the page, see WidgetHandler.
    def OnProcessMessageReceived(
        self,
        browser: cef.CefBrowser,
        frame: cef.CefFrame,
        source_process: cef.cef_process_id_t,
        message: cef.CefProcessMessage,
    ) -> bool:
        command = message.GetName()

        if command == 'drag':
            # Windows moves the window as if the clock was its title bar.
            ReleaseCapture()
            PostMessageW(self.hwnd, WM_NCLBUTTONDOWN, HTCAPTION, 0)
            return True

        if command == 'close':
            browser.GetHost().CloseBrowser(False)
            return True

        if command != 'pin':
            return False

        pin_arguments = message.GetArgumentList()

        if not pin_arguments:
            return False

        SetWindowPos(
            self.hwnd,
            HWND_TOPMOST if pin_arguments.GetBool(0) else HWND_NOTOPMOST,
            0,
            0,
            0,
            0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE,
        )
        return True

    # CefLifeSpanHandler methods:
    def OnAfterCreated(self, browser: cef.CefBrowser) -> None:
        self.browser = browser

    def OnBeforeClose(self, browser: cef.CefBrowser) -> None:
        self.browser = None

        DestroyWindow(self.hwnd)
        DeleteDC(self.dc)
        DeleteObject(self.bitmap)
        cef.CefQuitMessageLoop()

    # CefDisplayHandler methods:
    def OnCursorChange(
        self,
        browser: cef.CefBrowser,
        cursor: int | None,
        type: cef.cef_cursor_type_t,
        custom_cursor_info: cef.CefCursorInfo,
    ) -> bool:
        self.cursor = cursor

        SetCursor(cursor)
        return True

    # CefRenderHandler methods:
    def GetViewRect(self, browser: cef.CefBrowser, rect: cef.CefRect) -> None:
        rect.Set(0, 0, kWidth, kHeight)

    def GetScreenInfo(self, browser: cef.CefBrowser, screen_info: cef.CefScreenInfo) -> bool:
        screen_info.device_scale_factor = self.scale

        return True

    def GetScreenPoint(
        self,
        browser: cef.CefBrowser,
        viewX: int,
        viewY: int,
        screenX: ctypes.c_int,
        screenY: ctypes.c_int,
    ) -> bool:
        screen_point = w.POINT(round(viewX * self.scale), round(viewY * self.scale))

        ClientToScreen(self.hwnd, ctypes.byref(screen_point))

        screenX.value, screenY.value = screen_point.x, screen_point.y

        return True

    def OnPaint(
        self,
        browser: cef.CefBrowser,
        type: cef.cef_paint_element_type_t,
        dirtyRects: list[cef.CefRect],
        buffer: memoryview,
        width: int,
        height: int,
    ) -> None:
        # Popups like <select> lists come as PET_POPUP, the page has none.
        if type != cef.PET_VIEW:
            return

        if len(self.pixels) != len(buffer):
            bits = ctypes.c_void_p()
            bitmap = CreateDIBSection(
                self.dc,
                ctypes.byref(
                    BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), width, -height, 1, 32)
                ),
                0,
                ctypes.byref(bits),
                None,
                0,
            )

            SelectObject(self.dc, bitmap)
            DeleteObject(self.bitmap)

            self.bitmap = bitmap
            self.pixels = memoryview(
                (ctypes.c_ubyte * len(buffer)).from_address(bits.value or 0)
            ).cast('B')

        # The layered window takes the whole image each time. It wants premultiplied
        # BGRA, which is what the browser paints.
        self.pixels[:] = buffer

        UpdateLayeredWindow(
            self.hwnd,
            None,
            None,
            ctypes.byref(w.SIZE(width, height)),
            self.dc,
            ctypes.byref(w.POINT()),
            0,
            ctypes.byref(self.blend),
            ULW_ALPHA,
        )
