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
    libX11, 'XTranslateCoordinates', ctypes.c_int, Display, Window, Window, ctypes.c_int, ctypes.c_int, Int, Int,
    ctypes.POINTER(Window),
)
XQueryPointer = Function(
    libX11,
    'XQueryPointer',
    ctypes.c_int,
    Display,
    Window,
    ctypes.POINTER(Window),
    ctypes.POINTER(Window),
    Int,
    Int,
    Int,
    Int,
    ctypes.POINTER(ctypes.c_uint),
)
XUngrabPointer = Function(libX11, 'XUngrabPointer', ctypes.c_int, Display, ctypes.c_ulong)
XSendEvent = Function(libX11, 'XSendEvent', ctypes.c_int, Display, Window, ctypes.c_int, ctypes.c_long, ctypes.POINTER(XEvent))
XPending = Function(libX11, 'XPending', ctypes.c_int, Display)
XNextEvent = Function(libX11, 'XNextEvent', ctypes.c_int, Display, ctypes.POINTER(XEvent))
XLookupString = Function(
    libX11, 'XLookupString', ctypes.c_int, ctypes.POINTER(XKeyEvent), ctypes.c_char_p, ctypes.c_int,
    ctypes.POINTER(ctypes.c_ulong), ctypes.c_void_p,
)
XLookupKeysym = Function(libX11, 'XLookupKeysym', ctypes.c_ulong, ctypes.POINTER(XKeyEvent), ctypes.c_int)
XFlush = Function(libX11, 'XFlush', ctypes.c_int, Display)

GUnixFDSourceFunc = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_void_p)
g_unix_fd_add = Function(libglib, 'g_unix_fd_add', ctypes.c_uint, ctypes.c_int, ctypes.c_int, GUnixFDSourceFunc, ctypes.c_void_p)
g_source_remove = Function(libglib, 'g_source_remove', ctypes.c_int, ctypes.c_uint)

TrueColor, AllocNone, InputOutput, ZPixmap, CurrentTime = 4, 0, 1, 2, 0
CWBackPixel, CWBorderPixel, CWEventMask, CWColormap = 0x2, 0x8, 0x800, 0x2000
USPosition, PMinSize, PMaxSize = 0x1, 0x10, 0x20
XA_ATOM, XA_CARDINAL = 4, 6
PropModeReplace = 0
G_IO_IN = 1
KeyPressMask, KeyReleaseMask, ButtonPressMask, ButtonReleaseMask = 0x1, 0x2, 0x4, 0x8
LeaveWindowMask, PointerMotionMask, ExposureMask, FocusChangeMask = 0x20, 0x40, 0x8000, 0x200000
SubstructureNotifyMask, SubstructureRedirectMask = 0x80000, 0x100000
KeyPress, KeyRelease, ButtonPress, ButtonRelease, MotionNotify = 2, 3, 4, 5, 6
LeaveNotify, FocusIn, FocusOut, Expose, ClientMessage = 8, 9, 10, 12, 33
NotifyNormal = 0
ShiftMask, LockMask, ControlMask, Mod1Mask, Mod2Mask = 0x1, 0x2, 0x4, 0x8, 0x10
Button1Mask, Button2Mask, Button3Mask = 0x100, 0x200, 0x400
MOTIF_HINTS_DECORATIONS = 0x2
NET_WM_MOVERESIZE_MOVE = 8
NET_WM_STATE_REMOVE, NET_WM_STATE_ADD = 0, 1

kButtons = {1: cef.MBT_LEFT, 2: cef.MBT_MIDDLE, 3: cef.MBT_RIGHT}

# Wheel buttons: (x, y) direction, scrolled the pixels cefclient does for a tick.
kWheel = {4: (0, 1), 5: (0, -1), 6: (1, 0), 7: (-1, 0)}
kScrollPixels = 40

# The longest two clicks of a double click are apart, GTK's default.
kDoubleClickTime = 400

# X keysyms the browser knows by another key code, letters and digits are the same.
kKeyboardCodes = {
    0xFF08: 0x08,  # BackSpace
    0xFF09: 0x09,  # Tab
    0xFF0D: 0x0D,  # Return
    0xFF8D: 0x0D,  # KP_Enter
    0xFF1B: 0x1B,  # Escape
    0x0020: 0x20,  # space
    0xFF55: 0x21,  # Page_Up
    0xFF56: 0x22,  # Page_Down
    0xFF57: 0x23,  # End
    0xFF50: 0x24,  # Home
    0xFF51: 0x25,  # Left
    0xFF52: 0x26,  # Up
    0xFF53: 0x27,  # Right
    0xFF54: 0x28,  # Down
    0xFF63: 0x2D,  # Insert
    0xFFFF: 0x2E,  # Delete
    0xFFE1: 0x10,  # Shift_L
    0xFFE2: 0x10,  # Shift_R
    0xFFE3: 0x11,  # Control_L
    0xFFE4: 0x11,  # Control_R
    0xFFE9: 0x12,  # Alt_L
    0xFFEA: 0x12,  # Alt_R
    0xFFE5: 0x14,  # Caps_Lock
    0xFF7F: 0x90,  # Num_Lock
    0xFFAA: 0x6A,  # KP_Multiply
    0xFFAB: 0x6B,  # KP_Add
    0xFFAD: 0x6D,  # KP_Subtract
    0xFFAE: 0x6E,  # KP_Decimal
    0xFFAF: 0x6F,  # KP_Divide
    **{0xFFB0 + digit: 0x60 + digit for digit in range(10)},  # KP_0...
    **{0xFFBE + number: 0x70 + number for number in range(12)},  # F1...
    **{ord(key): code for key, code in zip(';=,-./`[\\]\'', (0xBA, 0xBB, 0xBC, 0xBD, 0xBE, 0xBF, 0xC0, 0xDB, 0xDC, 0xDD, 0xDE))},
}

# Keys that type a control character.
kCharacters = {0xFF08: 0x08, 0xFF09: 0x09, 0xFF0D: 0x0D, 0xFF8D: 0x0D, 0xFF1B: 0x1B}

# Size of the page in DIPs, the window is this times the monitor scale.
kWidth, kHeight = 340, 460
kMargin = 24


def KeyboardCode(keysym: int) -> int:
    if ord('a') <= keysym <= ord('z'):
        return keysym - 0x20
    if ord('A') <= keysym <= ord('Z') or ord('0') <= keysym <= ord('9'):
        return keysym
    return kKeyboardCodes.get(keysym, 0)


def Character(keysym: int) -> int:
    if 0x20 <= keysym <= 0x7E or 0xA0 <= keysym <= 0xFF:
        return keysym
    if 0xFFB0 <= keysym <= 0xFFB9:
        return keysym - 0xFFB0 + ord('0')
    # Unicode keysyms, the browser takes a UTF-16 unit.
    if keysym & 0xFF000000 == 0x01000000 and keysym & 0xFFFFFF <= 0xFFFF:
        return keysym & 0xFFFF
    return kCharacters.get(keysym, 0)


def Modifiers(state: int) -> int:
    modifiers = 0
    for mask, flag in (
        (ShiftMask, cef.EVENTFLAG_SHIFT_DOWN),
        (ControlMask, cef.EVENTFLAG_CONTROL_DOWN),
        (Mod1Mask, cef.EVENTFLAG_ALT_DOWN),
        (LockMask, cef.EVENTFLAG_CAPS_LOCK_ON),
        (Mod2Mask, cef.EVENTFLAG_NUM_LOCK_ON),
        (Button1Mask, cef.EVENTFLAG_LEFT_MOUSE_BUTTON),
        (Button2Mask, cef.EVENTFLAG_MIDDLE_MOUSE_BUTTON),
        (Button3Mask, cef.EVENTFLAG_RIGHT_MOUSE_BUTTON),
    ):
        if state & mask:
            modifiers |= flag
    return modifiers


class Widget(cef.CefClient, cef.CefLifeSpanHandler, cef.CefDisplayHandler, cef.CefRenderHandler):
    def __init__(self) -> None:
        cef.CefClient.__init__(self)
        cef.CefLifeSpanHandler.__init__(self)
        cef.CefDisplayHandler.__init__(self)
        cef.CefRenderHandler.__init__(self)

        self.browser: cef.CefBrowser | None = None
        self.click_count = 1
        self.last_click = (0, 0)

        # A connection of its own, Chromium's is busy with its own windows.
        self.display = XOpenDisplay(None)
        assert self.display
        self.root = XDefaultRootWindow(self.display)

        # Xft.dpi is the scale desktops give X11 apps, 96 is 1.
        resources = XResourceManagerString(self.display) or b''
        dpi = re.search(rb'Xft\.dpi:\s*([\d.]+)', resources)
        self.scale = float(dpi[1]) / 96 if dpi else 1.0
        self.size = (round(kWidth * self.scale), round(kHeight * self.scale))

        # 32 bits visual, its alpha shows the desktop through.
        self.visual = XVisualInfo()
        assert XMatchVisualInfo(self.display, XDefaultScreen(self.display), 32, TrueColor, self.visual)
        attributes = XSetWindowAttributes()
        attributes.colormap = XCreateColormap(self.display, self.root, self.visual.visual, AllocNone)
        attributes.event_mask = (
            KeyPressMask
            | KeyReleaseMask
            | ButtonPressMask
            | ButtonReleaseMask
            | LeaveWindowMask
            | PointerMotionMask
            | ExposureMask
            | FocusChangeMask
        )
        flags = CWBackPixel | CWBorderPixel | CWEventMask | CWColormap
        x, y = self.WorkAreaCorner()
        self.window = XCreateWindow(
            self.display, self.root, x, y, *self.size, 0, 32, InputOutput, self.visual.visual, flags, attributes
        )
        self.colormap = attributes.colormap
        self.gc = XCreateGC(self.display, self.window, 0, None)
        self.image: int | None = None
        self.pixels = (ctypes.c_ubyte * 0)()

        # Placed where it was asked to, at a size of its own and without the
        # window manager's title bar.
        XStoreName(self.display, self.window, b'Widget')
        hints = XSizeHints(USPosition | PMinSize | PMaxSize, x, y, *self.size, *self.size, *self.size)
        XSetWMNormalHints(self.display, self.window, hints)
        self.SetProperty('_MOTIF_WM_HINTS', '_MOTIF_WM_HINTS', MOTIF_HINTS_DECORATIONS, 0, 0, 0, 0)
        self.SetProperty('_NET_WM_STATE', XA_ATOM, self.Atom('_NET_WM_STATE_ABOVE'))
        self.SetProperty('_NET_WM_PID', XA_CARDINAL, os.getpid())

        # The window manager asks before closing it, Alt+F4 included.
        protocols = (ctypes.c_ulong * 1)(self.Atom('WM_DELETE_WINDOW'))
        XSetWMProtocols(self.display, self.window, protocols, 1)

        XMapWindow(self.display, self.window)
        XFlush(self.display)

        # CEF's message loop is GLib's on Linux, the window's events are read
        # whenever the X connection has some.
        self.events = GUnixFDSourceFunc(self.OnXEvents)
        self.source = g_unix_fd_add(XConnectionNumber(self.display), G_IO_IN, self.events, None)

    def Atom(self, name: str) -> int:
        return XInternAtom(self.display, name.encode(), False)

    def SetProperty(self, name: str, type: str | int, *values: int) -> None:
        atom = self.Atom(type) if isinstance(type, str) else type
        data = (ctypes.c_long * len(values))(*values)
        XChangeProperty(self.display, self.window, self.Atom(name), atom, 32, PropModeReplace, data, len(values))

    # Top right corner of the desktop, past panels and docks.
    def WorkAreaCorner(self) -> tuple[int, int]:
        type, format, count, remaining = ctypes.c_ulong(), ctypes.c_int(), ctypes.c_ulong(), ctypes.c_ulong()
        data = ctypes.POINTER(ctypes.c_long)()
        workarea = XInternAtom(self.display, b'_NET_WORKAREA', False)
        XGetWindowProperty(
            self.display, self.root, workarea, 0, 4, False, XA_CARDINAL, type, format, count, remaining, data
        )
        if count.value >= 4:
            left, top, width = data[0], data[1], data[2]
        else:
            left, top, width = 0, 0, XDisplayWidth(self.display, XDefaultScreen(self.display))
        if data:
            XFree(data)
        return left + width - round((kWidth + kMargin) * self.scale), top + round(kMargin * self.scale)

    # Asks the window manager to change the window, like any app's request.
    def SendToWindowManager(self, message_type: str, *data: int) -> None:
        event = XEvent()
        event.xclient.type = ClientMessage
        event.xclient.window = self.window
        event.xclient.message_type = self.Atom(message_type)
        event.xclient.format = 32
        event.xclient.data[: len(data)] = data
        XSendEvent(self.display, self.root, False, SubstructureNotifyMask | SubstructureRedirectMask, event)
        XFlush(self.display)

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetRenderHandler(self) -> cef.CefRenderHandler:
        return self

    def MouseEvent(self, x: int, y: int, state: int) -> cef.CefMouseEvent:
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
