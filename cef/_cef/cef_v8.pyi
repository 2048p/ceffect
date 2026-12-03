# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias, overload
from typing_extensions import Buffer
from .cef_base import CefBaseRefCounted
from .cef_browser import CefBrowser
from .cef_frame import CefFrame
from .cef_task import CefTaskRunner
from .internal.cef_ptr import CefRefPtr
from .internal.cef_string_wrappers import CefString
from .internal.cef_time_wrappers import CefBaseTime
from .internal.cef_types import cef_v8_propertyattribute_t

class CefV8Context:
    """
    Class representing a V8 context handle. V8 handles can only be accessed from
    the thread on which they are created. Valid threads for creating a V8 handle
    include the render process main thread (TID_RENDERER) and WebWorker threads.
    A task runner for posting tasks on the associated thread can be retrieved
    via the CefV8Context::GetTaskRunner() method.
    """

    @staticmethod
    def GetCurrentContext() -> CefV8Context | None:
        """
        Returns the current (top) context object in the V8 context stack.
        """

    @staticmethod
    def GetEnteredContext() -> CefV8Context | None:
        """
        Returns the entered (bottom) context object in the V8 context stack.
        """

    @staticmethod
    def InContext() -> bool:
        """
        Returns true if V8 is currently inside a context.
        """

    def GetTaskRunner(self, /) -> CefTaskRunner | None:
        """
        Returns the task runner associated with this context. V8 handles can only
        be accessed from the thread on which they are created. This method can be
        called on any render process thread.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if the underlying handle is valid and it can be accessed on
        the current thread. Do not call any other methods if this method returns
        false.
        """

    def GetBrowser(self, /) -> CefBrowser | None:
        """
        Returns the browser for this context. This method will return an empty
        reference for WebWorker contexts.
        """

    def GetFrame(self, /) -> CefFrame | None:
        """
        Returns the frame for this context. This method will return an empty
        reference for WebWorker contexts.
        """

    def GetGlobal(self, /) -> CefV8Value | None:
        """
        Returns the global object for this context. The context must be entered
        before calling this method.
        """

    def Enter(self, /) -> bool:
        """
        Enter this context. A context must be explicitly entered before creating a
        V8 Object, Array, Function or Date asynchronously. Exit() must be called
        the same number of times as Enter() before releasing this context. V8
        objects belong to the context in which they are created. Returns true if
        the scope was entered successfully.
        """

    def Exit(self, /) -> bool:
        """
        Exit this context. Call this method only after calling Enter(). Returns
        true if the scope was exited successfully.
        """

    def IsSame(self, that: CefV8Context | None, /) -> bool:
        """
        Returns true if this object is pointing to the same handle as |that|
        object.
        """

    def Eval(
        self,
        code: str,
        script_url: str,
        start_line: int,
        retval: CefRefPtr[CefV8Value],
        exception: CefRefPtr[CefV8Exception],
        /,
    ) -> bool:
        """
        Execute a string of JavaScript code in this V8 context. The |script_url|
        parameter is the URL where the script in question can be found, if any.
        The |start_line| parameter is the base line number to use for error
        reporting. On success |retval| will be set to the return value, if any,
        and the function will return true. On failure |exception| will be set to
        the exception, if any, and the function will return false.
        """

class CefV8Handler:
    """
    Interface that should be implemented to handle V8 function calls. The
    methods of this class will be called on the thread associated with the V8
    function.
    """

    def __init__(self, /) -> None: ...
    def Execute(
        self,
        name: str,
        object: CefV8Value,
        arguments: list[CefV8Value],
        retval: CefRefPtr[CefV8Value],
        exception: CefString,
        /,
    ) -> bool:
        """
        Handle execution of the function identified by |name|. |object| is the
        receiver ('this' object) of the function. |arguments| is the list of
        arguments passed to the function. If execution succeeds set |retval| to
        the function return value. If execution fails set |exception| to the
        exception that will be thrown. Return true if execution was handled.
        """

class CefV8Accessor:
    """
    Interface that should be implemented to handle V8 accessor calls. Accessor
    identifiers are registered by calling CefV8Value::SetValue(). The methods
    of this class will be called on the thread associated with the V8 accessor.
    """

    def __init__(self, /) -> None: ...
    def Get(self, name: str, object: CefV8Value, retval: CefRefPtr[CefV8Value], exception: CefString, /) -> bool:
        """
        Handle retrieval the accessor value identified by |name|. |object| is the
        receiver ('this' object) of the accessor. If retrieval succeeds set
        |retval| to the return value. If retrieval fails set |exception| to the
        exception that will be thrown. Return true if accessor retrieval was
        handled.
        """

    def Set(self, name: str, object: CefV8Value, value: CefV8Value, exception: CefString, /) -> bool:
        """
        Handle assignment of the accessor value identified by |name|. |object| is
        the receiver ('this' object) of the accessor. |value| is the new value
        being assigned to the accessor. If assignment fails set |exception| to the
        exception that will be thrown. Return true if accessor assignment was
        handled.
        """

class CefV8Interceptor:
    """
    Interface that should be implemented to handle V8 interceptor calls. The
    methods of this class will be called on the thread associated with the V8
    interceptor. Interceptor's named property handlers (with first argument of
    type CefString) are called when object is indexed by string. Indexed
    property handlers (with first argument of type int) are called when object
    is indexed by integer.
    """

    def __init__(self, /) -> None: ...
    @overload
    def Get(self, name: str, object: CefV8Value, retval: CefRefPtr[CefV8Value], exception: CefString, /) -> bool:
        """
        Handle retrieval of the interceptor value identified by |name|. |object|
        is the receiver ('this' object) of the interceptor. If retrieval succeeds,
        set |retval| to the return value. If the requested value does not exist,
        don't set either |retval| or |exception|. If retrieval fails, set
        |exception| to the exception that will be thrown. If the property has an
        associated accessor, it will be called only if you don't set |retval|.
        Return true if interceptor retrieval was handled, false otherwise.
        """

    @overload
    def Get(self, index: int, object: CefV8Value, retval: CefRefPtr[CefV8Value], exception: CefString, /) -> bool:
        """
        Handle retrieval of the interceptor value identified by |index|. |object|
        is the receiver ('this' object) of the interceptor. If retrieval succeeds,
        set |retval| to the return value. If the requested value does not exist,
        don't set either |retval| or |exception|. If retrieval fails, set
        |exception| to the exception that will be thrown.
        Return true if interceptor retrieval was handled, false otherwise.
        """

    @overload
    def Set(self, name: str, object: CefV8Value, value: CefV8Value, exception: CefString, /) -> bool:
        """
        Handle assignment of the interceptor value identified by |name|. |object|
        is the receiver ('this' object) of the interceptor. |value| is the new
        value being assigned to the interceptor. If assignment fails, set
        |exception| to the exception that will be thrown. This setter will always
        be called, even when the property has an associated accessor.
        Return true if interceptor assignment was handled, false otherwise.
        """

    @overload
    def Set(self, index: int, object: CefV8Value, value: CefV8Value, exception: CefString, /) -> bool:
        """
        Handle assignment of the interceptor value identified by |index|. |object|
        is the receiver ('this' object) of the interceptor. |value| is the new
        value being assigned to the interceptor. If assignment fails, set
        |exception| to the exception that will be thrown.
        Return true if interceptor assignment was handled, false otherwise.
        """

class CefV8Exception:
    """
    Class representing a V8 exception. The methods of this class may be called
    on any render process thread.
    """

    def GetMessage(self, /) -> str:
        """
        Returns the exception message.
        """

