# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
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
    library_function = getattr(library, name)

    library_function.restype, library_function.argtypes = restype, argtypes

    return library_function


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
        *[
            (field_name, ctypes.c_int)
            for field_name in ('x', 'y', 'width', 'height', 'min_width', 'min_height', 'max_width')
        ],
        *[
            (field_name, ctypes.c_int)
            for field_name in (
                'max_height',
                'width_inc',
                'height_inc',
                'min_aspect_x',
                'min_aspect_y',
            )
        ],
        *[
            (field_name, ctypes.c_int)
            for field_name in (
                'max_aspect_x',
                'max_aspect_y',
                'base_width',
                'base_height',
                'win_gravity',
            )
        ],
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
    _fields_ = [
        *kHeader,
        *kPointer,
        ('state', ctypes.c_uint),
        ('button', ctypes.c_uint),
        ('same_screen', ctypes.c_int),
    ]


class XKeyEvent(ctypes.Structure):
    _fields_ = [
        *kHeader,
        *kPointer,
        ('state', ctypes.c_uint),
        ('keycode', ctypes.c_uint),
        ('same_screen', ctypes.c_int),
    ]


class XMotionEvent(ctypes.Structure):
    _fields_ = [
        *kHeader,
        *kPointer,
        ('state', ctypes.c_uint),
        ('is_hint', ctypes.c_char),
        ('same_screen', ctypes.c_int),
    ]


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
    _fields_ = [
        *kHeader,
        ('message_type', ctypes.c_ulong),
        ('format', ctypes.c_int),
        ('data', ctypes.c_long * 5),
    ]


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
    libX11,
    'XMatchVisualInfo',
    ctypes.c_int,
    Display,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.POINTER(XVisualInfo),
)
XCreateColormap = Function(
    libX11, 'XCreateColormap', ctypes.c_ulong, Display, Window, ctypes.c_void_p, ctypes.c_int
)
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
XResizeWindow = Function(
    libX11, 'XResizeWindow', ctypes.c_int, Display, Window, ctypes.c_uint, ctypes.c_uint
)
XStoreName = Function(libX11, 'XStoreName', ctypes.c_int, Display, Window, ctypes.c_char_p)
XSetWMNormalHints = Function(
    libX11, 'XSetWMNormalHints', None, Display, Window, ctypes.POINTER(XSizeHints)
)
XSetWMProtocols = Function(
    libX11,
    'XSetWMProtocols',
    ctypes.c_int,
    Display,
    Window,
    ctypes.POINTER(ctypes.c_ulong),
    ctypes.c_int,
)
XInternAtom = Function(
    libX11, 'XInternAtom', ctypes.c_ulong, Display, ctypes.c_char_p, ctypes.c_int
)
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
XCreateGC = Function(
    libX11, 'XCreateGC', ctypes.c_void_p, Display, Window, ctypes.c_ulong, ctypes.c_void_p
)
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
    libX11,
    'XTranslateCoordinates',
    ctypes.c_int,
    Display,
    Window,
    Window,
    ctypes.c_int,
    ctypes.c_int,
    Int,
    Int,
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
XSendEvent = Function(
    libX11,
    'XSendEvent',
    ctypes.c_int,
    Display,
    Window,
    ctypes.c_int,
    ctypes.c_long,
    ctypes.POINTER(XEvent),
)
XPending = Function(libX11, 'XPending', ctypes.c_int, Display)
XNextEvent = Function(libX11, 'XNextEvent', ctypes.c_int, Display, ctypes.POINTER(XEvent))
XLookupString = Function(
    libX11,
    'XLookupString',
    ctypes.c_int,
    ctypes.POINTER(XKeyEvent),
    ctypes.c_char_p,
    ctypes.c_int,
    ctypes.POINTER(ctypes.c_ulong),
    ctypes.c_void_p,
)
XLookupKeysym = Function(
    libX11, 'XLookupKeysym', ctypes.c_ulong, ctypes.POINTER(XKeyEvent), ctypes.c_int
)
XFlush = Function(libX11, 'XFlush', ctypes.c_int, Display)

GUnixFDSourceFunc = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_void_p)
g_unix_fd_add = Function(
    libglib,
    'g_unix_fd_add',
    ctypes.c_uint,
    ctypes.c_int,
    ctypes.c_int,
    GUnixFDSourceFunc,
    ctypes.c_void_p,
)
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
    **{0xFFBE + function_key: 0x70 + function_key for function_key in range(12)},  # F1...
    **{
        ord(symbol): key_code
        for symbol, key_code in zip(
            ";=,-./`[\\]'", (0xBA, 0xBB, 0xBC, 0xBD, 0xBE, 0xBF, 0xC0, 0xDB, 0xDC, 0xDD, 0xDE)
        )
    },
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


def ControlCharacter(key_code: int) -> int:
    if not ord('A') <= key_code <= ord('Z'):
        return 0

    return key_code - ord('A') + 1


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
        if not state & mask:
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
        self.click_count = 1
        self.last_click = (0, 0)

        # A connection of its own, Chromium's is busy with its own windows.
        self.display = XOpenDisplay(None)

        assert self.display

        self.root = XDefaultRootWindow(self.display)

        # Xft.dpi is the scale desktops give X11 apps, 96 is 1.
        dpi_match = re.search(rb'Xft\.dpi:\s*([\d.]+)', XResourceManagerString(self.display) or b'')
        self.scale = float(dpi_match[1]) / 96 if dpi_match else 1.0
        self.size = (round(kWidth * self.scale), round(kHeight * self.scale))

        # 32 bits visual, its alpha shows the desktop through.
        self.visual = XVisualInfo()

        assert XMatchVisualInfo(
            self.display, XDefaultScreen(self.display), 32, TrueColor, self.visual
        )

        window_attributes = XSetWindowAttributes()

        window_attributes.colormap = XCreateColormap(
            self.display, self.root, self.visual.visual, AllocNone
        )
        window_attributes.event_mask = (
            KeyPressMask
            | KeyReleaseMask
            | ButtonPressMask
            | ButtonReleaseMask
            | LeaveWindowMask
            | PointerMotionMask
            | ExposureMask
            | FocusChangeMask
        )

        corner_x, corner_y = self.WorkAreaCorner()

        self.window = XCreateWindow(
            self.display,
            self.root,
            corner_x,
            corner_y,
            *self.size,
            0,
            32,
            InputOutput,
            self.visual.visual,
            CWBackPixel | CWBorderPixel | CWEventMask | CWColormap,
            window_attributes,
        )
        self.colormap = window_attributes.colormap
        self.gc = XCreateGC(self.display, self.window, 0, None)
        self.image: int | None = None
        self.pixels = (ctypes.c_ubyte * 0)()

        # Placed where it was asked to, at a size of its own and without the
        # window manager's title bar.
        XStoreName(self.display, self.window, b'Widget')
        XSetWMNormalHints(
            self.display,
            self.window,
            XSizeHints(
                USPosition | PMinSize | PMaxSize,
                corner_x,
                corner_y,
                *self.size,
                *self.size,
                *self.size,
            ),
        )
        self.SetProperty('_MOTIF_WM_HINTS', '_MOTIF_WM_HINTS', MOTIF_HINTS_DECORATIONS, 0, 0, 0, 0)
        self.SetProperty('_NET_WM_STATE', XA_ATOM, self.Atom('_NET_WM_STATE_ABOVE'))
        self.SetProperty('_NET_WM_PID', XA_CARDINAL, os.getpid())

        # The window manager asks before closing it, Alt+F4 included.
        self.delete_window = self.Atom('WM_DELETE_WINDOW')

        XSetWMProtocols(self.display, self.window, (ctypes.c_ulong * 1)(self.delete_window), 1)

        XMapWindow(self.display, self.window)
        XFlush(self.display)

        # CEF's message loop is GLib's on Linux, the window's events are read
        # whenever the X connection has some.
        self.events = GUnixFDSourceFunc(self.OnXEvents)
        self.source = g_unix_fd_add(XConnectionNumber(self.display), G_IO_IN, self.events, None)

    def Atom(self, name: str) -> int:
        return XInternAtom(self.display, name.encode(), False)

    def SetProperty(self, name: str, type: str | int, *values: int) -> None:
        XChangeProperty(
            self.display,
            self.window,
            self.Atom(name),
            self.Atom(type) if isinstance(type, str) else type,
            32,
            PropModeReplace,
            (ctypes.c_long * len(values))(*values),
            len(values),
        )

    # Top right corner of the desktop, past panels and docks.
    def WorkAreaCorner(self) -> tuple[int, int]:
        actual_type, actual_format, item_count, bytes_after = (
            ctypes.c_ulong(),
            ctypes.c_int(),
            ctypes.c_ulong(),
            ctypes.c_ulong(),
        )
        work_area = ctypes.POINTER(ctypes.c_long)()

        XGetWindowProperty(
            self.display,
            self.root,
            self.Atom('_NET_WORKAREA'),
            0,
            4,
            False,
            XA_CARDINAL,
            actual_type,
            actual_format,
            item_count,
            bytes_after,
            work_area,
        )

        if item_count.value >= 4:
            left, top, width = work_area[0], work_area[1], work_area[2]
        else:
            left, top, width = 0, 0, XDisplayWidth(self.display, XDefaultScreen(self.display))

        if work_area:
            XFree(work_area)

        return left + width - round((kWidth + kMargin) * self.scale), top + round(
            kMargin * self.scale
        )

    # Asks the window manager to change the window, like any app's request.
    def SendToWindowManager(self, message_type: str, *data: int) -> None:
        client_event = XEvent()

        client_event.xclient.type = ClientMessage
        client_event.xclient.window = self.window
        client_event.xclient.message_type = self.Atom(message_type)
        client_event.xclient.format = 32
        client_event.xclient.data[: len(data)] = data

        XSendEvent(
            self.display,
            self.root,
            False,
            SubstructureNotifyMask | SubstructureRedirectMask,
            client_event,
        )
        XFlush(self.display)

    def GetLifeSpanHandler(self) -> cef.CefLifeSpanHandler:
        return self

    def GetDisplayHandler(self) -> cef.CefDisplayHandler:
        return self

    def GetRenderHandler(self) -> cef.CefRenderHandler:
        return self

    def MouseEvent(self, x: int, y: int, state: int) -> cef.CefMouseEvent:
        # The window has physical pixels, the browser wants DIPs.
        mouse_event = cef.CefMouseEvent()

        mouse_event.x = round(x / self.scale)
        mouse_event.y = round(y / self.scale)
        mouse_event.modifiers = Modifiers(state)

        return mouse_event

    def OnXEvents(self, fd: int, condition: int, data: int | None) -> int:
        x_event = XEvent()

        while self.source and XPending(self.display):
            XNextEvent(self.display, x_event)
            self.OnXEvent(x_event)

        return True

    def OnButtonEvent(
        self,
        host: cef.CefBrowserHost,
        button_event: XButtonEvent,
        mouse_up: bool,
    ) -> None:
        mouse_event = self.MouseEvent(button_event.x, button_event.y, button_event.state)

        if button_event.button in kWheel and not mouse_up:
            wheel_x, wheel_y = kWheel[button_event.button]

            host.SendMouseWheelEvent(
                mouse_event,
                wheel_x * kScrollPixels,
                wheel_y * kScrollPixels,
            )
            return

        if button_event.button not in kButtons:
            return

        # X has no double clicks, a second press soon after the first is one.
        if not mouse_up:
            self.click_count = self.ClickCount(button_event)
            self.last_click = (button_event.button, button_event.time)

        host.SendMouseClickEvent(
            mouse_event,
            kButtons[button_event.button],
            mouse_up,
            self.click_count,
        )

    def OnMotionEvent(self, host: cef.CefBrowserHost, motion_event: XMotionEvent) -> None:
        host.SendMouseMoveEvent(
            self.MouseEvent(motion_event.x, motion_event.y, motion_event.state),
            False,
        )

    def OnLeaveEvent(self, host: cef.CefBrowserHost, crossing_event: XCrossingEvent) -> None:
        if crossing_event.mode != NotifyNormal:
            return

        host.SendMouseMoveEvent(
            self.MouseEvent(crossing_event.x, crossing_event.y, crossing_event.state),
            True,
        )

    def OnKeyEvent(self, host: cef.CefBrowserHost, xkey: XKeyEvent, key_down: bool) -> None:
        keysym = ctypes.c_ulong()

        XLookupString(xkey, ctypes.create_string_buffer(8), 8, keysym, None)

        # Letters and symbols go by their unshifted key, the keypad by what Num Lock makes it.
        key_event = cef.CefKeyEvent()

        key_event.type = cef.KEYEVENT_RAWKEYDOWN if key_down else cef.KEYEVENT_KEYUP
        key_event.windows_key_code = KeyboardCode(
            keysym.value if 0xFF80 <= keysym.value <= 0xFFB9 else XLookupKeysym(xkey, 0)
        )
        key_event.native_key_code = xkey.keycode
        key_event.modifiers = Modifiers(xkey.state)
        key_event.unmodified_character = Character(keysym.value)
        key_event.character = key_event.unmodified_character

        # With Ctrl held letters type control characters, like a terminal.
        if xkey.state & ControlMask:
            key_event.character = ControlCharacter(key_event.windows_key_code)

        host.SendKeyEvent(key_event)

        if not key_down:
            return

        if not key_event.character:
            return

        key_event.type = cef.KEYEVENT_CHAR

        host.SendKeyEvent(key_event)

    def OnExposeEvent(self) -> None:
        if not self.image:
            return

        XPutImage(self.display, self.window, self.gc, self.image, 0, 0, 0, 0, *self.size)

    def OnXEvent(self, event: XEvent) -> None:
        if not self.browser:
            return

        host = self.browser.GetHost()

        if not host:
            return

        if event.type in (ButtonPress, ButtonRelease):
            button = event.xbutton
            mouse_event = self.MouseEvent(button.x, button.y, button.state)
            mouse_up = event.type == ButtonRelease
            if button.button in kWheel and not mouse_up:
                x, y = kWheel[button.button]
                host.SendMouseWheelEvent(mouse_event, x * kScrollPixels, y * kScrollPixels)
            elif button.button in kButtons:
                # X has no double clicks, a second press soon after the first is one.
                if not mouse_up:
                    last_button, last_time = self.last_click
                    double = self.click_count == 1 and button.button == last_button
                    self.click_count = 2 if double and button.time - last_time < kDoubleClickTime else 1
                    self.last_click = (button.button, button.time)
                host.SendMouseClickEvent(mouse_event, kButtons[button.button], mouse_up, self.click_count)
        elif event.type == MotionNotify:
            motion = event.xmotion
            host.SendMouseMoveEvent(self.MouseEvent(motion.x, motion.y, motion.state), False)
        elif event.type == LeaveNotify and event.xcrossing.mode == NotifyNormal:
            crossing = event.xcrossing
            host.SendMouseMoveEvent(self.MouseEvent(crossing.x, crossing.y, crossing.state), True)
        elif event.type in (KeyPress, KeyRelease):
            key = event.xkey
            keysym = ctypes.c_ulong()
            XLookupString(key, ctypes.create_string_buffer(8), 8, keysym, None)
            # Letters and symbols go by their unshifted key, the keypad by what Num Lock makes it.
            unshifted = XLookupKeysym(key, 0)
            key_event = cef.CefKeyEvent()
            key_event.type = cef.KEYEVENT_RAWKEYDOWN if event.type == KeyPress else cef.KEYEVENT_KEYUP
            key_event.windows_key_code = KeyboardCode(keysym.value if 0xFF80 <= keysym.value <= 0xFFB9 else unshifted)
            key_event.native_key_code = key.keycode
            key_event.modifiers = Modifiers(key.state)
            key_event.unmodified_character = Character(keysym.value)
            # With Ctrl held letters type control characters, like a terminal.
            if key.state & ControlMask:
                code = key_event.windows_key_code
                key_event.character = code - ord('A') + 1 if ord('A') <= code <= ord('Z') else 0
            else:
                key_event.character = key_event.unmodified_character
            host.SendKeyEvent(key_event)
            if event.type == KeyPress and key_event.character:
                key_event.type = cef.KEYEVENT_CHAR
                host.SendKeyEvent(key_event)
        elif event.type in (FocusIn, FocusOut):
            host.SetFocus(event.type == FocusIn)
        elif event.type == Expose and self.image:
            XPutImage(self.display, self.window, self.gc, self.image, 0, 0, 0, 0, *self.size)
        elif event.type == ClientMessage and event.xclient.data[0] == self.delete_window:
            host.CloseBrowser(False)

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
            # The window manager moves the window as if the clock was its title
            # bar, it takes the pointer from the window to do so.
            root, child = Window(), Window()
            x, y, window_x, window_y, mask = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_uint()
            XQueryPointer(self.display, self.window, root, child, x, y, window_x, window_y, mask)
            XUngrabPointer(self.display, CurrentTime)
            self.SendToWindowManager('_NET_WM_MOVERESIZE', x.value, y.value, NET_WM_MOVERESIZE_MOVE, 1, 1)
            browser.GetHost().SendCaptureLostEvent()
        elif command == 'pin' and (arguments := message.GetArgumentList()):
            action = NET_WM_STATE_ADD if arguments.GetBool(0) else NET_WM_STATE_REMOVE
            self.SendToWindowManager('_NET_WM_STATE', action, self.Atom('_NET_WM_STATE_ABOVE'), 0, 1)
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
        g_source_remove(self.source)
        self.source = 0
        if self.image:
            XFree(self.image)
        XFreeGC(self.display, self.gc)
        XDestroyWindow(self.display, self.window)
        XFreeColormap(self.display, self.colormap)
        XCloseDisplay(self.display)
        cef.CefQuitMessageLoop()

    # CefDisplayHandler methods:
    def OnCursorChange(
        self, browser: cef.CefBrowser, cursor: int | None, type: cef.cef_cursor_type_t, custom_cursor_info: cef.CefCursorInfo
    ) -> bool:
        XDefineCursor(self.display, self.window, cursor or 0)
        XFlush(self.display)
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
        x, y, child = ctypes.c_int(), ctypes.c_int(), Window()
        x_view, y_view = round(viewX * self.scale), round(viewY * self.scale)
        XTranslateCoordinates(self.display, self.window, self.root, x_view, y_view, x, y, child)
        screenX.value, screenY.value = x.value, y.value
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
            if self.image:
                XFree(self.image)
            self.pixels = (ctypes.c_ubyte * len(buffer))()
            self.image = XCreateImage(self.display, self.visual.visual, 32, ZPixmap, 0, self.pixels, width, height, 32, 0)
            if self.size != (width, height):
                self.size = (width, height)
                XResizeWindow(self.display, self.window, width, height)

        # The window takes premultiplied ARGB, the bytes of which are the
        # browser's BGRA. Only what changed goes to the X server.
        memoryview(self.pixels).cast('B')[:] = buffer
        for rect in dirtyRects:
            XPutImage(
                self.display, self.window, self.gc, self.image, rect.x, rect.y, rect.x, rect.y, rect.width, rect.height
            )
        XFlush(self.display)
