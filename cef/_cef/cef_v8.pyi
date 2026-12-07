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
    def Get(
        self, name: str, object: CefV8Value, retval: CefRefPtr[CefV8Value], exception: CefString, /
    ) -> bool:
        """
        Handle retrieval the accessor value identified by |name|. |object| is the
        receiver ('this' object) of the accessor. If retrieval succeeds set
        |retval| to the return value. If retrieval fails set |exception| to the
        exception that will be thrown. Return true if accessor retrieval was
        handled.
        """

    def Set(
        self, name: str, object: CefV8Value, value: CefV8Value, exception: CefString, /
    ) -> bool:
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
    def Get(
        self, name: str, object: CefV8Value, retval: CefRefPtr[CefV8Value], exception: CefString, /
    ) -> bool:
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
    def Get(
        self, index: int, object: CefV8Value, retval: CefRefPtr[CefV8Value], exception: CefString, /
    ) -> bool:
        """
        Handle retrieval of the interceptor value identified by |index|. |object|
        is the receiver ('this' object) of the interceptor. If retrieval succeeds,
        set |retval| to the return value. If the requested value does not exist,
        don't set either |retval| or |exception|. If retrieval fails, set
        |exception| to the exception that will be thrown.
        Return true if interceptor retrieval was handled, false otherwise.
        """

    @overload
    def Set(
        self, name: str, object: CefV8Value, value: CefV8Value, exception: CefString, /
    ) -> bool:
        """
        Handle assignment of the interceptor value identified by |name|. |object|
        is the receiver ('this' object) of the interceptor. |value| is the new
        value being assigned to the interceptor. If assignment fails, set
        |exception| to the exception that will be thrown. This setter will always
        be called, even when the property has an associated accessor.
        Return true if interceptor assignment was handled, false otherwise.
        """

    @overload
    def Set(
        self, index: int, object: CefV8Value, value: CefV8Value, exception: CefString, /
    ) -> bool:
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

    def GetSourceLine(self, /) -> str:
        """
        Returns the line of source code that the exception occurred within.
        """

    def GetScriptResourceName(self, /) -> str:
        """
        Returns the resource name for the script from where the function causing
        the error originates.
        """

    def GetLineNumber(self, /) -> int:
        """
        Returns the 1-based number of the line where the error occurred or 0 if
        the line number is unknown.
        """

    def GetStartPosition(self, /) -> int:
        """
        Returns the index within the script of the first character where the error
        occurred.
        """

    def GetEndPosition(self, /) -> int:
        """
        Returns the index within the script of the last character where the error
        occurred.
        """

    def GetStartColumn(self, /) -> int:
        """
        Returns the index within the line of the first character where the error
        occurred.
        """

    def GetEndColumn(self, /) -> int:
        """
        Returns the index within the line of the last character where the error
        occurred.
        """

class CefV8ArrayBufferReleaseCallback:
    """
    Callback interface that is passed to CefV8Value::CreateArrayBuffer.
    """

    def __init__(self, /) -> None: ...
    def ReleaseBuffer(self, buffer: Buffer | None, /) -> None:
        """
        Called to release |buffer| when the ArrayBuffer JS object is garbage
        collected. |buffer| is the value that was passed to CreateArrayBuffer
        along with this object.
        """

class CefV8BackingStore:
    """
    Class representing a V8 ArrayBuffer backing store. The backing store holds
    the memory that backs an ArrayBuffer. It must be created on a thread with a
    valid V8 isolate (renderer main thread or WebWorker thread). Once created,
    the Data() pointer can be safely read/written from any thread. This allows
    expensive operations like memcpy to be performed on a background thread
    before creating the ArrayBuffer on the V8 thread.

    The backing store is consumed when passed to
    CefV8Value::CreateArrayBufferFromBackingStore(), after which IsValid()
    returns false.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...
    @staticmethod
    def Create(byte_length: int, /) -> CefV8BackingStore | None:
        """
        Create a new backing store with allocated memory of |byte_length| bytes.
        The memory is uninitialized. This method must be called on a thread with a
        valid V8 isolate. The returned object can safely be passed to other
        threads. Returns nullptr on failure.
        """

    def Data(self, /) -> memoryview | None:
        """
        Returns a pointer to the allocated memory, or nullptr if the backing
        store has been consumed or is otherwise invalid. The pointer is safe to
        read/write from any thread. The caller must ensure all writes are complete
        before passing this object to CreateArrayBufferFromBackingStore().
        Pointers obtained from this method should not be retained after calling
        CreateArrayBufferFromBackingStore(), as the memory will then be owned by
        the ArrayBuffer and subject to V8 garbage collection.
        """

    def ByteLength(self, /) -> int:
        """
        Returns the size of the allocated memory in bytes, or 0 if the backing
        store has been consumed.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this backing store has not yet been consumed by
        CreateArrayBufferFromBackingStore().
        """

class CefV8Value:
    """
    Class representing a V8 value handle. V8 handles can only be accessed from
    the thread on which they are created. Valid threads for creating a V8 handle
    include the render process main thread (TID_RENDERER) and WebWorker threads.
    A task runner for posting tasks on the associated thread can be retrieved
    via the CefV8Context::GetTaskRunner() method.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...

    PropertyAttribute: TypeAlias = cef_v8_propertyattribute_t
    @staticmethod
    def CreateUndefined() -> CefV8Value | None:
        """
        Create a new CefV8Value object of type undefined.
        """

    @staticmethod
    def CreateNull() -> CefV8Value | None:
        """
        Create a new CefV8Value object of type null.
        """

    @staticmethod
    def CreateBool(value: bool, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type bool.
        """

    @staticmethod
    def CreateInt(value: int, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type int.
        """

    @staticmethod
    def CreateUInt(value: int, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type unsigned int.
        """

    @staticmethod
    def CreateDouble(value: float, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type double.
        """

    @staticmethod
    def CreateDate(date: CefBaseTime, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type Date. This method should only be
        called from within the scope of a CefRenderProcessHandler, CefV8Handler or
        CefV8Accessor callback, or in combination with calling Enter() and Exit()
        on a stored CefV8Context reference.
        """

    @staticmethod
    def CreateString(value: str, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type string.
        """

    @staticmethod
    def CreateObject(
        accessor: CefV8Accessor | None, interceptor: CefV8Interceptor | None, /
    ) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type object with optional accessor
        and/or interceptor. This method should only be called from within the
        scope of a CefRenderProcessHandler, CefV8Handler or CefV8Accessor
        callback, or in combination with calling Enter() and Exit() on a stored
        CefV8Context reference.
        """

    @staticmethod
    def CreateArray(length: int, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type array with the specified |length|.
        If |length| is negative the returned array will have length 0. This method
        should only be called from within the scope of a CefRenderProcessHandler,
        CefV8Handler or CefV8Accessor callback, or in combination with calling
        Enter() and Exit() on a stored CefV8Context reference.
        """

    @staticmethod
    def CreateArrayBuffer(
        buffer: Buffer | None,
        length: int,
        release_callback: CefV8ArrayBufferReleaseCallback | None,
        /,
    ) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type ArrayBuffer which wraps the
        provided |buffer| of size |length| bytes. The ArrayBuffer is externalized,
        meaning that it does not own |buffer|. The caller is responsible for
        freeing |buffer| when requested via a call to
        CefV8ArrayBufferReleaseCallback::ReleaseBuffer. This method should only
        be called from within the scope of a CefRenderProcessHandler, CefV8Handler
        or CefV8Accessor callback, or in combination with calling Enter() and
        Exit() on a stored CefV8Context reference.

        NOTE: Always returns nullptr when V8 sandbox is enabled.
        """

    @staticmethod
    def CreateArrayBufferWithCopy(buffer: Buffer | None, length: int, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type ArrayBuffer which copies the
        provided |buffer| of size |length| bytes.
        This method should only be called from within the scope of a
        CefRenderProcessHandler, CefV8Handler or CefV8Accessor callback, or in
        combination with calling Enter() and Exit() on a stored CefV8Context
        reference.
        """

    @staticmethod
    def CreateArrayBufferFromBackingStore(
        backing_store: CefV8BackingStore | None, /
    ) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type ArrayBuffer from a backing store
        previously created with CefV8BackingStore::Create(). This is a zero-copy
        operation - the ArrayBuffer uses the memory already allocated by the
        backing store. The backing store is consumed and becomes invalid after
        this call. This method should only be called from within the scope of a
        CefRenderProcessHandler, CefV8Handler or CefV8Accessor callback, or in
        combination with calling Enter() and Exit() on a stored CefV8Context
        reference.
        """

    @staticmethod
    def CreateFunction(name: str, handler: CefV8Handler | None, /) -> CefV8Value | None:
        """
        Create a new CefV8Value object of type function. This method should only
        be called from within the scope of a CefRenderProcessHandler, CefV8Handler
        or CefV8Accessor callback, or in combination with calling Enter() and
        Exit() on a stored CefV8Context reference.
        """

    @staticmethod
    def CreatePromise() -> CefV8Value | None:
        """
        Create a new CefV8Value object of type Promise. This method should only be
        called from within the scope of a CefRenderProcessHandler, CefV8Handler or
        CefV8Accessor callback, or in combination with calling Enter() and Exit()
        on a stored CefV8Context reference.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if the underlying handle is valid and it can be accessed on
        the current thread. Do not call any other methods if this method returns
        false.
        """

    def IsUndefined(self, /) -> bool:
        """
        True if the value type is undefined.
        """

    def IsNull(self, /) -> bool:
        """
        True if the value type is null.
        """

    def IsBool(self, /) -> bool:
        """
        True if the value type is bool.
        """

    def IsInt(self, /) -> bool:
        """
        True if the value type is int.
        """

    def IsUInt(self, /) -> bool:
        """
        True if the value type is unsigned int.
        """

    def IsDouble(self, /) -> bool:
        """
        True if the value type is double.
        """

    def IsDate(self, /) -> bool:
        """
        True if the value type is Date.
        """

    def IsString(self, /) -> bool:
        """
        True if the value type is string.
        """

    def IsObject(self, /) -> bool:
        """
        True if the value type is object.
        """

    def IsArray(self, /) -> bool:
        """
        True if the value type is array.
        """

    def IsArrayBuffer(self, /) -> bool:
        """
        True if the value type is an ArrayBuffer.
        """

    def IsFunction(self, /) -> bool:
        """
        True if the value type is function.
        """

    def IsPromise(self, /) -> bool:
        """
        True if the value type is a Promise.
        """

    def IsSame(self, that: CefV8Value | None, /) -> bool:
        """
        Returns true if this object is pointing to the same handle as |that|
        object.
        """

    def GetBoolValue(self, /) -> bool:
        """
        Return a bool value.
        """

    def GetIntValue(self, /) -> int:
        """
        Return an int value.
        """

    def GetUIntValue(self, /) -> int:
        """
        Return an unsigned int value.
        """

    def GetDoubleValue(self, /) -> float:
        """
        Return a double value.
        """

    def GetDateValue(self, /) -> CefBaseTime:
        """
        Return a Date value.
        """

    def GetStringValue(self, /) -> str:
        """
        Return a string value.
        """

    def IsUserCreated(self, /) -> bool:
        """
        Returns true if this is a user created object.
        """

    def HasException(self, /) -> bool:
        """
        Returns true if the last method call resulted in an exception. This
        attribute exists only in the scope of the current CEF value object.
        """

    def GetException(self, /) -> CefV8Exception | None:
        """
        Returns the exception resulting from the last method call. This attribute
        exists only in the scope of the current CEF value object.
        """

    def ClearException(self, /) -> bool:
        """
        Clears the last exception and returns true on success.
        """

    def WillRethrowExceptions(self, /) -> bool:
        """
        Returns true if this object will re-throw future exceptions. This
        attribute exists only in the scope of the current CEF value object.
        """

    def SetRethrowExceptions(self, rethrow: bool, /) -> bool:
        """
        Set whether this object will re-throw future exceptions. By default
        exceptions are not re-thrown. If a exception is re-thrown the current
        context should not be accessed again until after the exception has been
        caught and not re-thrown. Returns true on success. This attribute exists
        only in the scope of the current CEF value object.
        """

    @overload
    def HasValue(self, key: str, /) -> bool:
        """
        Returns true if the object has a value with the specified identifier.
        """

    @overload
    def HasValue(self, index: int, /) -> bool:
        """
        Returns true if the object has a value with the specified identifier.
        """

    @overload
    def DeleteValue(self, key: str, /) -> bool:
        """
        Deletes the value with the specified identifier and returns true on
        success. Returns false if this method is called incorrectly or an
        exception is thrown. For read-only and don't-delete values this method
        will return true even though deletion failed.
        """

    @overload
    def DeleteValue(self, index: int, /) -> bool:
        """
        Deletes the value with the specified identifier and returns true on
        success. Returns false if this method is called incorrectly, deletion
        fails or an exception is thrown. For read-only and don't-delete values
        this method will return true even though deletion failed.
        """

    @overload
    def GetValue(self, key: str, /) -> CefV8Value | None:
        """
        Returns the value with the specified identifier on success. Returns NULL
        if this method is called incorrectly or an exception is thrown.
        """

    @overload
    def GetValue(self, index: int, /) -> CefV8Value | None:
        """
        Returns the value with the specified identifier on success. Returns NULL
        if this method is called incorrectly or an exception is thrown.
        """

    @overload
    def SetValue(
        self, key: str, value: CefV8Value | None, attribute: cef_v8_propertyattribute_t, /
    ) -> bool:
        """
        Associates a value with the specified identifier and returns true on
        success. Returns false if this method is called incorrectly or an
        exception is thrown. For read-only values this method will return true
        even though assignment failed.
        """

    @overload
    def SetValue(self, index: int, value: CefV8Value | None, /) -> bool:
        """
        Associates a value with the specified identifier and returns true on
        success. Returns false if this method is called incorrectly or an
        exception is thrown. For read-only values this method will return true
        even though assignment failed.
        """

    @overload
    def SetValue(self, key: str, attribute: cef_v8_propertyattribute_t, /) -> bool:
        """
        Registers an identifier and returns true on success. Access to the
        identifier will be forwarded to the CefV8Accessor instance passed to
        CefV8Value::CreateObject(). Returns false if this method is called
        incorrectly or an exception is thrown. For read-only values this method
        will return true even though assignment failed.
        """

    def GetKeys(self, keys: list[str], /) -> bool:
        """
        Read the keys for the object's values into the specified vector. Integer-
        based keys will also be returned as strings.
        """

    def SetUserData(self, user_data: CefBaseRefCounted | None, /) -> bool:
        """
        Sets the user data for this object and returns true on success. Returns
        false if this method is called incorrectly. This method can only be called
        on user created objects.
        """

    def GetUserData(self, /) -> CefBaseRefCounted | None:
        """
        Returns the user data, if any, assigned to this object.
        """

    def GetExternallyAllocatedMemory(self, /) -> int:
        """
        Returns the amount of externally allocated memory registered for the
        object.
        """

    def AdjustExternallyAllocatedMemory(self, change_in_bytes: int, /) -> int:
        """
        Adjusts the amount of registered external memory for the object. Used to
        give V8 an indication of the amount of externally allocated memory that is
        kept alive by JavaScript objects. V8 uses this information to decide when
        to perform global garbage collection. Each CefV8Value tracks the amount of
        external memory associated with it and automatically decreases the global
        total by the appropriate amount on its destruction. |change_in_bytes|
        specifies the number of bytes to adjust by. This method returns the number
        of bytes associated with the object after the adjustment. This method can
        only be called on user created objects.
        """

    def GetArrayLength(self, /) -> int:
        """
        Returns the number of elements in the array.
        """

    def GetArrayBufferReleaseCallback(self, /) -> CefV8ArrayBufferReleaseCallback | None: ...
    def NeuterArrayBuffer(self, /) -> bool:
        """
        Prevent the ArrayBuffer from using it's memory block by setting the length
        to zero. This operation cannot be undone. If the ArrayBuffer was created
        with CreateArrayBuffer then CefV8ArrayBufferReleaseCallback::ReleaseBuffer
        will be called to release the underlying buffer.
        """

    def GetArrayBufferByteLength(self, /) -> int:
        """
        Returns the length (in bytes) of the ArrayBuffer.
        """

    def GetArrayBufferData(self, /) -> memoryview | None:
        """
        Returns a pointer to the beginning of the memory block for this
        ArrayBuffer backing store. The returned pointer is valid as long as the
        CefV8Value is alive.
        """

    def GetFunctionName(self, /) -> str:
        """
        Returns the function name.
        """

    def GetFunctionHandler(self, /) -> CefV8Handler | None:
        """
        Returns the function handler or NULL if not a CEF-created function.
        """

    def ExecuteFunction(
        self, object: CefV8Value | None, arguments: list[CefV8Value], /
    ) -> CefV8Value | None:
        """
        Execute the function using the current V8 context. This method should only
        be called from within the scope of a CefV8Handler or CefV8Accessor
        callback, or in combination with calling Enter() and Exit() on a stored
        CefV8Context reference. |object| is the receiver ('this' object) of the
        function. If |object| is empty the current context's global object will be
        used. |arguments| is the list of arguments that will be passed to the
        function. Returns the function return value on success. Returns NULL if
        this method is called incorrectly or an exception is thrown.
        """

    def ExecuteFunctionWithContext(
        self,
        context: CefV8Context | None,
        object: CefV8Value | None,
        arguments: list[CefV8Value],
        /,
    ) -> CefV8Value | None:
        """
        Execute the function using the specified V8 context. |object| is the
        receiver ('this' object) of the function. If |object| is empty the
        specified context's global object will be used. |arguments| is the list of
        arguments that will be passed to the function. Returns the function return
        value on success. Returns NULL if this method is called incorrectly or an
        exception is thrown.
        """

    def ResolvePromise(self, arg: CefV8Value | None, /) -> bool:
        """
        Resolve the Promise using the current V8 context. This method should only
        be called from within the scope of a CefV8Handler or CefV8Accessor
        callback, or in combination with calling Enter() and Exit() on a stored
        CefV8Context reference. |arg| is the argument passed to the resolved
        promise. Returns true on success. Returns false if this method is called
        incorrectly or an exception is thrown.
        """

    def RejectPromise(self, errorMsg: str, /) -> bool:
        """
        Reject the Promise using the current V8 context. This method should only
        be called from within the scope of a CefV8Handler or CefV8Accessor
        callback, or in combination with calling Enter() and Exit() on a stored
        CefV8Context reference. Returns true on success. Returns false if this
        method is called incorrectly or an exception is thrown.
        """

class CefV8StackTrace:
    """
    Class representing a V8 stack trace handle. V8 handles can only be accessed
    from the thread on which they are created. Valid threads for creating a V8
    handle include the render process main thread (TID_RENDERER) and WebWorker
    threads. A task runner for posting tasks on the associated thread can be
    retrieved via the CefV8Context::GetTaskRunner() method.
    """

    @staticmethod
    def GetCurrent(frame_limit: int, /) -> CefV8StackTrace | None:
        """
        Returns the stack trace for the currently active context. |frame_limit| is
        the maximum number of frames that will be captured.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if the underlying handle is valid and it can be accessed on
        the current thread. Do not call any other methods if this method returns
        false.
        """

    def GetFrameCount(self, /) -> int:
        """
        Returns the number of stack frames.
        """

    def GetFrame(self, index: int, /) -> CefV8StackFrame | None:
        """
        Returns the stack frame at the specified 0-based index.
        """

class CefV8StackFrame:
    """
    Class representing a V8 stack frame handle. V8 handles can only be accessed
    from the thread on which they are created. Valid threads for creating a V8
    handle include the render process main thread (TID_RENDERER) and WebWorker
    threads. A task runner for posting tasks on the associated thread can be
    retrieved via the CefV8Context::GetTaskRunner() method.
    """

    def IsValid(self, /) -> bool:
        """
        Returns true if the underlying handle is valid and it can be accessed on
        the current thread. Do not call any other methods if this method returns
        false.
        """

    def GetScriptName(self, /) -> str:
        """
        Returns the name of the resource script that contains the function.
        """

    def GetScriptNameOrSourceURL(self, /) -> str:
        """
        Returns the name of the resource script that contains the function or the
        sourceURL value if the script name is undefined and its source ends with
        a "//@ sourceURL=..." string.
        """

    def GetFunctionName(self, /) -> str:
        """
        Returns the name of the function.
        """

    def GetLineNumber(self, /) -> int:
        """
        Returns the 1-based line number for the function call or 0 if unknown.
        """

    def GetColumn(self, /) -> int:
        """
        Returns the 1-based column offset on the line for the function call or 0
        if unknown.
        """

    def IsEval(self, /) -> bool:
        """
        Returns true if the function was compiled using eval().
        """

    def IsConstructor(self, /) -> bool:
        """
        Returns true if the function was called as a constructor via "new".
        """

CefV8ValueList: TypeAlias = list[CefV8Value]

def CefRegisterExtension(
    extension_name: str, javascript_code: str, handler: CefV8Handler | None, /
) -> bool:
    """
    Register a new V8 extension with the specified JavaScript extension code and
    handler. Functions implemented by the handler are prototyped using the
    keyword 'native'. The calling of a native function is restricted to the
    scope in which the prototype of the native function is defined. This
    function may only be called on the render process main thread.

    Example JavaScript extension code:
    <pre>
      // create the 'example' global object if it doesn't already exist.
      if (!example)
        example = {};
      // create the 'example.test' global object if it doesn't already exist.
      if (!example.test)
        example.test = {};
      (function() {
        // Define the function 'example.test.myfunction'.
        example.test.myfunction = function() {
          // Call CefV8Handler::Execute() with the function name 'MyFunction'
          // and no arguments.
          native function MyFunction();
          return MyFunction();
        };
        // Define the getter function for parameter 'example.test.myparam'.
        example.test.__defineGetter__('myparam', function() {
          // Call CefV8Handler::Execute() with the function name 'GetMyParam'
          // and no arguments.
          native function GetMyParam();
          return GetMyParam();
        });
        // Define the setter function for parameter 'example.test.myparam'.
        example.test.__defineSetter__('myparam', function(b) {
          // Call CefV8Handler::Execute() with the function name 'SetMyParam'
          // and a single argument.
          native function SetMyParam();
          if(b) SetMyParam(b);
        });

        // Extension definitions can also contain normal JavaScript variables
        // and functions.
        var myint = 0;
        example.test.increment = function() {
          myint += 1;
          return myint;
        };
      })();
    </pre>

    Example usage in the page:
    <pre>
      // Call the function.
      example.test.myfunction();
      // Set the parameter.
      example.test.myparam = value;
      // Get the parameter.
      value = example.test.myparam;
      // Call another function.
      example.test.increment();
    </pre>
    """
