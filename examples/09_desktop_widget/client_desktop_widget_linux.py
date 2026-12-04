# Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes
import os
import re
from collections.abc import Callable
from typing import Any

import cef

libX11 = ctypes.CDLL('libX11.so.6')
libglib = ctypes.CDLL('libglib-2.0.so.0')


def Function(library: ctypes.CDLL, name: str, restype: Any, *argtypes: Any) -> Callable[..., Any]:
    function = getattr(library, name)
    function.restype, function.argtypes = restype, argtypes
    return function


class XVisualInfo(ctypes.Structure):
    _fields_ = [
        ('visual', ctypes.c_void_p),
        ('visualid', ctypes.c_ulong),
        ('screen', ctypes.c_int),
        ('depth', ctypes.c_int),
        ('class', ctypes.c_int),
        ('red_mask', ctypes.c_ulong),
        ('green_mask', ctypes.c_ulong),
        ('blue_mask', ctypes.c_ulong),
        ('colormap_size', ctypes.c_int),
        ('bits_per_rgb', ctypes.c_int),
    ]


class XSetWindowAttributes(ctypes.Structure):
    _fields_ = [
        ('background_pixmap', ctypes.c_ulong),
        ('background_pixel', ctypes.c_ulong),
        ('border_pixmap', ctypes.c_ulong),
        ('border_pixel', ctypes.c_ulong),
        ('bit_gravity', ctypes.c_int),
        ('win_gravity', ctypes.c_int),
        ('backing_store', ctypes.c_int),
        ('backing_planes', ctypes.c_ulong),
        ('backing_pixel', ctypes.c_ulong),
        ('save_under', ctypes.c_int),
        ('event_mask', ctypes.c_long),
        ('do_not_propagate_mask', ctypes.c_long),
        ('override_redirect', ctypes.c_int),
        ('colormap', ctypes.c_ulong),
        ('cursor', ctypes.c_ulong),
    ]


class XSizeHints(ctypes.Structure):
    _fields_ = [
        ('flags', ctypes.c_long),
        *[(name, ctypes.c_int) for name in ('x', 'y', 'width', 'height', 'min_width', 'min_height', 'max_width')],
        *[(name, ctypes.c_int) for name in ('max_height', 'width_inc', 'height_inc', 'min_aspect_x', 'min_aspect_y')],
        *[(name, ctypes.c_int) for name in ('max_aspect_x', 'max_aspect_y', 'base_width', 'base_height', 'win_gravity')],
    ]


kHeader = [
    ('type', ctypes.c_int),
    ('serial', ctypes.c_ulong),
    ('send_event', ctypes.c_int),
    ('display', ctypes.c_void_p),
    ('window', ctypes.c_ulong),
]
kPointer = [
    ('root', ctypes.c_ulong),
    ('subwindow', ctypes.c_ulong),
    ('time', ctypes.c_ulong),
    ('x', ctypes.c_int),
    ('y', ctypes.c_int),
    ('x_root', ctypes.c_int),
    ('y_root', ctypes.c_int),
]


class XButtonEvent(ctypes.Structure):
    _fields_ = [*kHeader, *kPointer, ('state', ctypes.c_uint), ('button', ctypes.c_uint), ('same_screen', ctypes.c_int)]


class XKeyEvent(ctypes.Structure):
    _fields_ = [*kHeader, *kPointer, ('state', ctypes.c_uint), ('keycode', ctypes.c_uint), ('same_screen', ctypes.c_int)]


class XMotionEvent(ctypes.Structure):
    _fields_ = [*kHeader, *kPointer, ('state', ctypes.c_uint), ('is_hint', ctypes.c_char), ('same_screen', ctypes.c_int)]


class XCrossingEvent(ctypes.Structure):
    _fields_ = [
        *kHeader,
        *kPointer,
        ('mode', ctypes.c_int),
        ('detail', ctypes.c_int),
        ('same_screen', ctypes.c_int),
        ('focus', ctypes.c_int),
        ('state', ctypes.c_uint),
    ]


class XClientMessageEvent(ctypes.Structure):
    _fields_ = [*kHeader, ('message_type', ctypes.c_ulong), ('format', ctypes.c_int), ('data', ctypes.c_long * 5)]


class XEvent(ctypes.Union):
    _fields_ = [
        ('type', ctypes.c_int),
        ('xbutton', XButtonEvent),
        ('xkey', XKeyEvent),
        ('xmotion', XMotionEvent),
        ('xcrossing', XCrossingEvent),
        ('xclient', XClientMessageEvent),
        ('pad', ctypes.c_long * 24),
    ]


Display, Window = ctypes.c_void_p, ctypes.c_ulong
Int = ctypes.POINTER(ctypes.c_int)
XOpenDisplay = Function(libX11, 'XOpenDisplay', Display, ctypes.c_char_p)
XCloseDisplay = Function(libX11, 'XCloseDisplay', ctypes.c_int, Display)
XDefaultScreen = Function(libX11, 'XDefaultScreen', ctypes.c_int, Display)
XDefaultRootWindow = Function(libX11, 'XDefaultRootWindow', Window, Display)
XDisplayWidth = Function(libX11, 'XDisplayWidth', ctypes.c_int, Display, ctypes.c_int)
XConnectionNumber = Function(libX11, 'XConnectionNumber', ctypes.c_int, Display)
XResourceManagerString = Function(libX11, 'XResourceManagerString', ctypes.c_char_p, Display)
XMatchVisualInfo = Function(
    libX11, 'XMatchVisualInfo', ctypes.c_int, Display, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.POINTER(XVisualInfo)
)
XCreateColormap = Function(libX11, 'XCreateColormap', ctypes.c_ulong, Display, Window, ctypes.c_void_p, ctypes.c_int)
XFreeColormap = Function(libX11, 'XFreeColormap', ctypes.c_int, Display, ctypes.c_ulong)
XCreateWindow = Function(
    libX11,
    'XCreateWindow',
    Window,
    Display,
    Window,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_uint,
    ctypes.c_uint,
    ctypes.c_uint,
    ctypes.c_int,
    ctypes.c_uint,
    ctypes.c_void_p,
    ctypes.c_ulong,
    ctypes.POINTER(XSetWindowAttributes),
)
XDestroyWindow = Function(libX11, 'XDestroyWindow', ctypes.c_int, Display, Window)
XMapWindow = Function(libX11, 'XMapWindow', ctypes.c_int, Display, Window)
XResizeWindow = Function(libX11, 'XResizeWindow', ctypes.c_int, Display, Window, ctypes.c_uint, ctypes.c_uint)
XStoreName = Function(libX11, 'XStoreName', ctypes.c_int, Display, Window, ctypes.c_char_p)
XSetWMNormalHints = Function(libX11, 'XSetWMNormalHints', None, Display, Window, ctypes.POINTER(XSizeHints))
XSetWMProtocols = Function(
    libX11, 'XSetWMProtocols', ctypes.c_int, Display, Window, ctypes.POINTER(ctypes.c_ulong), ctypes.c_int
)
XInternAtom = Function(libX11, 'XInternAtom', ctypes.c_ulong, Display, ctypes.c_char_p, ctypes.c_int)
XChangeProperty = Function(
    libX11,
    'XChangeProperty',
    ctypes.c_int,
    Display,
    Window,
    ctypes.c_ulong,
    ctypes.c_ulong,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_void_p,
    ctypes.c_int,
)
XGetWindowProperty = Function(
    libX11,
    'XGetWindowProperty',
    ctypes.c_int,
    Display,
    Window,
    ctypes.c_ulong,
    ctypes.c_long,
    ctypes.c_long,
    ctypes.c_int,
    ctypes.c_ulong,
    ctypes.POINTER(ctypes.c_ulong),
    Int,
    ctypes.POINTER(ctypes.c_ulong),
    ctypes.POINTER(ctypes.c_ulong),
    ctypes.POINTER(ctypes.POINTER(ctypes.c_long)),
)
XFree = Function(libX11, 'XFree', ctypes.c_int, ctypes.c_void_p)
XCreateGC = Function(libX11, 'XCreateGC', ctypes.c_void_p, Display, Window, ctypes.c_ulong, ctypes.c_void_p)
XFreeGC = Function(libX11, 'XFreeGC', ctypes.c_int, Display, ctypes.c_void_p)
XCreateImage = Function(
    libX11,
    'XCreateImage',
    ctypes.c_void_p,
    Display,
    ctypes.c_void_p,
    ctypes.c_uint,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_void_p,
    ctypes.c_uint,
    ctypes.c_uint,
    ctypes.c_int,
    ctypes.c_int,
)
XPutImage = Function(
    libX11,
    'XPutImage',
    ctypes.c_int,
    Display,
    Window,
    ctypes.c_void_p,
    ctypes.c_void_p,
    *[ctypes.c_int] * 4,
    ctypes.c_uint,
    ctypes.c_uint,
)
XDefineCursor = Function(libX11, 'XDefineCursor', ctypes.c_int, Display, Window, ctypes.c_ulong)
XTranslateCoordinates = Function(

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
    for key, flag in ((VK_SHIFT, cef.EVENTFLAG_SHIFT_DOWN), (VK_CONTROL, cef.EVENTFLAG_CONTROL_DOWN), (VK_MENU, cef.EVENTFLAG_ALT_DOWN)):
        if GetKeyState(key) & 0x8000:
            modifiers |= flag
    for key, flag in ((VK_CAPITAL, cef.EVENTFLAG_CAPS_LOCK_ON), (VK_NUMLOCK, cef.EVENTFLAG_NUM_LOCK_ON)):
        if GetKeyState(key) & 1:
            modifiers |= flag
    for button, flag in (
        (MK_LBUTTON, cef.EVENTFLAG_LEFT_MOUSE_BUTTON),
        (MK_RBUTTON, cef.EVENTFLAG_RIGHT_MOUSE_BUTTON),
        (MK_MBUTTON, cef.EVENTFLAG_MIDDLE_MOUSE_BUTTON),
    ):
        if buttons & button:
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
        self.blend = BLENDFUNCTION(0, 0, 255, 1)

        # Windows calls it as long as the window lives, it has to stay referenced.
        self.window_procedure = WNDPROC(self.WindowProcedure)
        instance = GetModuleHandleW(None)
        window_class = WNDCLASSEXW(
            ctypes.sizeof(WNDCLASSEXW), CS_DBLCLKS, self.window_procedure, 0, 0, instance, None, self.cursor
        )
        window_class.lpszClassName = 'CefDesktopWidget'
        RegisterClassExW(ctypes.byref(window_class))

        self.hwnd = CreateWindowExW(
            WS_EX_LAYERED | WS_EX_TOPMOST, 'CefDesktopWidget', 'Widget', WS_POPUP, 0, 0, 0, 0, None, None, instance, None
        )
        self.scale = GetDpiForWindow(self.hwnd) / 96

        # Top right corner of the desktop.
        work_area = w.RECT()
        SystemParametersInfoW(SPI_GETWORKAREA, 0, ctypes.byref(work_area), 0)
        x = work_area.right - round((kWidth + kMargin) * self.scale)
        y = work_area.top + round(kMargin * self.scale)
        SetWindowPos(self.hwnd, None, x, y, 0, 0, SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE)
        ShowWindow(self.hwnd, SW_SHOWNORMAL)

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetRenderHandler(self) -> cef.CefRenderHandler:
        return self

    def MouseEvent(self, x: int, y: int, buttons: int) -> cef.CefMouseEvent:
        # The window has physical pixels, the browser wants DIPs.
        event = cef.CefMouseEvent()
        event.x = round(x / self.scale)
        event.y = round(y / self.scale)
        event.modifiers = Modifiers(buttons)
        return event

    def WindowProcedure(self, hwnd: int, message: int, wParam: int, lParam: int) -> int:
        host = self.browser.GetHost() if self.browser else None
        if not host:
            return DefWindowProcW(hwnd, message, wParam, lParam)

        if message in kButtons:
            button, mouse_up, click_count = kButtons[message]
            if mouse_up:
                ReleaseCapture()
            else:
                SetCapture(hwnd)
                self.click_count = click_count
            event = self.MouseEvent(LowWord(lParam), HighWord(lParam), wParam)
            host.SendMouseClickEvent(event, button, mouse_up, self.click_count)
        elif message == WM_MOUSEMOVE:
            if not self.tracking_mouse:
                track = TRACKMOUSEEVENT(ctypes.sizeof(TRACKMOUSEEVENT), TME_LEAVE, hwnd, 0)
                self.tracking_mouse = TrackMouseEvent(ctypes.byref(track))
            host.SendMouseMoveEvent(self.MouseEvent(LowWord(lParam), HighWord(lParam), wParam), False)
        elif message == WM_MOUSELEAVE:
            self.tracking_mouse = False
            point = w.POINT()
            GetCursorPos(ctypes.byref(point))
            ScreenToClient(hwnd, ctypes.byref(point))
            host.SendMouseMoveEvent(self.MouseEvent(point.x, point.y, 0), True)
        elif message in (WM_MOUSEWHEEL, WM_MOUSEHWHEEL):
            # Wheel events come with screen coordinates.
            point = w.POINT(LowWord(lParam), HighWord(lParam))
            ScreenToClient(hwnd, ctypes.byref(point))
            delta = HighWord(wParam)
            event = self.MouseEvent(point.x, point.y, LowWord(wParam))
            if message == WM_MOUSEWHEEL:
                host.SendMouseWheelEvent(event, 0, delta)
            else:
                host.SendMouseWheelEvent(event, delta, 0)
        elif message == WM_CAPTURECHANGED:
            host.SendCaptureLostEvent()
        elif message in kKeys:
            event = cef.CefKeyEvent()
            event.type = kKeys[message]
            event.windows_key_code = wParam
            event.native_key_code = lParam
            event.is_system_key = message in (WM_SYSKEYDOWN, WM_SYSKEYUP, WM_SYSCHAR)
            event.modifiers = Modifiers()
            host.SendKeyEvent(event)
            # Windows still turns Alt+F4 into WM_CLOSE.
            if message == WM_SYSKEYDOWN:
                return DefWindowProcW(hwnd, message, wParam, lParam)
        elif message in (WM_SETFOCUS, WM_KILLFOCUS):
            host.SetFocus(message == WM_SETFOCUS)
        elif message == WM_SETCURSOR and LowWord(lParam) == HTCLIENT:
            SetCursor(self.cursor)
            return 1
        elif message == WM_DPICHANGED:
            # Moved to a monitor with another scale, Windows suggests where the window goes.
            self.scale = LowWord(wParam) / 96
            rect = w.RECT.from_address(lParam)
            SetWindowPos(hwnd, None, rect.left, rect.top, 0, 0, SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE)
            host.NotifyScreenInfoChanged()
        elif message == WM_CLOSE:
            host.CloseBrowser(False)
        else:
            return DefWindowProcW(hwnd, message, wParam, lParam)
        return 0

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
        elif command == 'pin' and (arguments := message.GetArgumentList()):
            after = HWND_TOPMOST if arguments.GetBool(0) else HWND_NOTOPMOST
            SetWindowPos(self.hwnd, after, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE)
        elif command == 'close':
            browser.GetHost().CloseBrowser(False)
        else:
            return False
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
        self, browser: cef.CefBrowser, cursor: int | None, type: cef.cef_cursor_type_t, custom_cursor_info: cef.CefCursorInfo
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
        self, browser: cef.CefBrowser, viewX: int, viewY: int, screenX: ctypes.c_int, screenY: ctypes.c_int
    ) -> bool:
        point = w.POINT(round(viewX * self.scale), round(viewY * self.scale))
        ClientToScreen(self.hwnd, ctypes.byref(point))
        screenX.value, screenY.value = point.x, point.y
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
            header = BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), width, -height, 1, 32)
            bits = ctypes.c_void_p()
            bitmap = CreateDIBSection(self.dc, ctypes.byref(header), 0, ctypes.byref(bits), None, 0)
            SelectObject(self.dc, bitmap)
            DeleteObject(self.bitmap)
            self.bitmap = bitmap
            self.pixels = memoryview((ctypes.c_ubyte * len(buffer)).from_address(bits.value or 0)).cast('B')

        # The layered window takes the whole image each time. It wants premultiplied
        # BGRA, which is what the browser paints.
        self.pixels[:] = buffer
        size = w.SIZE(width, height)
        UpdateLayeredWindow(
            self.hwnd, None, None, ctypes.byref(size), self.dc, ctypes.byref(w.POINT()), 0, ctypes.byref(self.blend), ULW_ALPHA
        )


# Gives the page widget.drag(), widget.pin(on) and widget.close(), in the renderer
# process. Each sends the browser process a message named after the function.
class WidgetHandler(cef.CefV8Handler):
    def Execute(
        self,
        name: str,
        object: cef.CefV8Value,
        arguments: list[cef.CefV8Value],
        retval: cef.CefRefPtr[cef.CefV8Value],
        exception: cef.CefString,
    ) -> bool:
        context = cef.CefV8Context.GetCurrentContext()
        frame = context.GetFrame() if context else None
        message = cef.CefProcessMessage.Create(name)
        if frame and message and (message_arguments := message.GetArgumentList()):
            if arguments:
                message_arguments.SetBool(0, arguments[0].GetBoolValue())
            frame.SendProcessMessage(cef.PID_BROWSER, message)
        return True


class App(cef.CefApp, cef.CefBrowserProcessHandler, cef.CefRenderProcessHandler):
    def __init__(self) -> None:
        cef.CefApp.__init__(self)
        cef.CefBrowserProcessHandler.__init__(self)
        cef.CefRenderProcessHandler.__init__(self)

    def GetBrowserProcessHandler(self) -> cef.CefBrowserProcessHandler:
        return self

    def GetRenderProcessHandler(self) -> cef.CefRenderProcessHandler:
        return self

    # CefBrowserProcessHandler methods:
    def OnContextInitialized(self) -> None:
        widget = Widget()

        window_info = cef.CefWindowInfo()
        window_info.SetAsWindowless(widget.hwnd)

        # Transparent where the page is, the desktop shows through.
        settings = cef.CefBrowserSettings()
        settings.windowless_frame_rate = 60
        settings.background_color = 0

        html = HTML.encode()
        url = 'data:text/html;base64,' + cef.CefURIEncode(cef.CefBase64Encode(html, len(html)), False)
        cef.CefBrowserHost.CreateBrowser(window_info, widget, url, settings, None, None)

    # CefRenderProcessHandler methods:
    def OnContextCreated(self, browser: cef.CefBrowser, frame: cef.CefFrame, context: cef.CefV8Context) -> None:
        handler = WidgetHandler()
        widget = cef.CefV8Value.CreateObject(None, None)
        global_object = context.GetGlobal()
        if not widget or not global_object:
            return
        for name in ('drag', 'pin', 'close'):
            widget.SetValue(name, cef.CefV8Value.CreateFunction(name, handler), cef.V8_PROPERTY_ATTRIBUTE_READONLY)
        global_object.SetValue('widget', widget, cef.V8_PROPERTY_ATTRIBUTE_READONLY)


def main() -> int:
    main_args = cef.CefMainArgs(GetModuleHandleW(None))
    app = App()

    exit_code = cef.CefExecuteProcess(main_args, app, None)
    if exit_code >= 0:
        return exit_code

    settings = cef.CefSettings()
    settings.no_sandbox = True
    settings.windowless_rendering_enabled = True

    if not cef.CefInitialize(main_args, settings, app, None):
        return cef.CefGetExitCode()

    cef.CefRunMessageLoop()
    cef.CefShutdown()
    return 0


HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body { margin: 0; height: 100%; background: transparent; overflow: hidden; }
  body { font: 14px 'Segoe UI', system-ui; color: #e8eaf4; user-select: none; }
  .card {
    position: absolute; inset: 16px; display: flex; flex-direction: column; overflow: hidden;
    border-radius: 18px; background: rgba(24, 26, 38, 0.86); box-shadow: 0 8px 22px rgba(0, 0, 0, 0.45);
  }
  header { position: relative; padding: 18px 20px 14px; cursor: grab; }
  #time { font-size: 46px; font-weight: 300; }
  #date { color: #99a; }
  .buttons { position: absolute; top: 12px; right: 12px; display: flex; gap: 4px; }
  .buttons button {
    width: 28px; height: 28px; border: 0; border-radius: 8px; background: none; color: #778; font-size: 14px; cursor: pointer;
  }
  .buttons button:hover { background: rgba(255, 255, 255, 0.08); color: #fff; }
  #pin.on { color: #7cf; }
  form { margin: 0 16px; }
  input[type=text] {
    width: 100%; box-sizing: border-box; padding: 8px 12px; border: 1px solid #334; border-radius: 10px; outline: none;
    background: rgba(255, 255, 255, 0.06); color: inherit; font: inherit;
  }
  input[type=text]:focus { border-color: #7cf; }
  ul { flex: 1; margin: 10px 0 14px; padding: 0 16px; overflow-y: auto; list-style: none; }
  li { display: flex; align-items: center; gap: 10px; padding: 6px 6px; border-radius: 8px; }
  li:hover { background: rgba(255, 255, 255, 0.05); }
  li span { flex: 1; }
  li.done span { color: #667; text-decoration: line-through; }
  li button { border: 0; background: none; color: #667; cursor: pointer; visibility: hidden; }
  li:hover button { visibility: visible; }
</style>
</head>
<body>
<div class="card">
  <header id="header">
    <div id="time"></div>
    <div id="date"></div>
    <div class="buttons">
      <button id="pin" class="on" title="Keep on top">&#9650;</button>
      <button id="close" title="Close">&#10005;</button>
    </div>
  </header>
  <form id="form"><input type="text" id="task" placeholder="Add a task and press Enter" autocomplete="off"></form>
  <ul id="list"></ul>
</div>
<script>
function tick() {
  const now = new Date();
  document.getElementById('time').textContent = now.toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
  document.getElementById('date').textContent = now.toLocaleDateString([], {weekday: 'long', month: 'long', day: 'numeric'});
}
tick();
setInterval(tick, 1000);

function add(text) {
  const item = document.createElement('li');
  item.innerHTML = '<input type="checkbox"><span></span><button title="Remove">&#10005;</button>';
  item.querySelector('span').textContent = text;
  item.querySelector('input').onchange = event => item.classList.toggle('done', event.target.checked);
  item.querySelector('button').onclick = () => item.remove();
  document.getElementById('list').append(item);
}
['Drag me by the clock', 'Type a task below', 'Scroll the list with the wheel'].forEach(add);

document.getElementById('form').onsubmit = event => {
  event.preventDefault();
  const task = document.getElementById('task');
  if (task.value.trim()) add(task.value.trim());
  task.value = '';
};
document.getElementById('header').onmousedown = event => {
  if (event.button === 0 && !event.target.closest('button')) widget.drag();
};
document.getElementById('pin').onclick = event => widget.pin(event.currentTarget.classList.toggle('on'));
document.getElementById('close').onclick = () => widget.close();
</script>
</body>
</html>
"""


if __name__ == '__main__':
    sys.exit(main())
