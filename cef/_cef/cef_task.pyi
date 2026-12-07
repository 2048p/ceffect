# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from collections.abc import Callable
from typing import TypeAlias, overload

from .internal.cef_types import cef_thread_id_t

class CefTask:
    """
    Implement this interface for asynchronous task execution. If the task is
    posted successfully and if the associated message loop is still running then
    the Execute() method will be called on the target thread. If the task fails
    to post then the task object may be destroyed on the source thread instead
    of the target thread. For this reason be cautious when performing work in
    the task object destructor.
    """

    def __init__(self, /) -> None: ...
    def Execute(self, /) -> None:
        """
        Method that will be executed on the target thread.
        """

class CefTaskRunner:
    """
    Class that asynchronously executes tasks on the associated thread. It is
    safe to call the methods of this class on any thread.

    CEF maintains multiple internal threads that are used for handling different
    types of tasks in different processes. The cef_thread_id_t definitions in
    cef_types.h list the common CEF threads. Task runners are also available for
    other CEF threads as appropriate (for example, V8 WebWorker threads).
    """

    @staticmethod
    def GetForCurrentThread() -> CefTaskRunner | None:
        """
        Returns the task runner for the current thread. Only CEF threads will have
        task runners. An empty reference will be returned if this method is called
        on an invalid thread.
        """

    @staticmethod
    def GetForThread(threadId: cef_thread_id_t, /) -> CefTaskRunner | None:
        """
        Returns the task runner for the specified CEF thread.
        """

    def IsSame(self, that: CefTaskRunner | None, /) -> bool:
        """
        Returns true if this object is pointing to the same task runner as |that|
        object.
        """

    def BelongsToCurrentThread(self, /) -> bool:
        """
        Returns true if this task runner belongs to the current thread.
        """

    def BelongsToThread(self, threadId: cef_thread_id_t, /) -> bool:
        """
        Returns true if this task runner is for the specified CEF thread.
        """

    def PostTask(self, task: CefTask | None, /) -> bool:
        """
        Post a task for execution on the thread associated with this task runner.
        Execution will occur asynchronously.
        """

    def PostDelayedTask(self, task: CefTask | None, delay_ms: int, /) -> bool:
        """
        Post a task for delayed execution on the thread associated with this task
        runner. Execution will occur asynchronously. Delayed tasks are not
        supported on V8 WebWorker threads and will be executed without the
        specified delay.
        """

CefThreadId: TypeAlias = cef_thread_id_t

def CefCurrentlyOn(threadId: cef_thread_id_t, /) -> bool:
    """
    Returns true if called on the specified thread. Equivalent to using
    CefTaskRunner::GetForThread(threadId)->BelongsToCurrentThread().
    """

@overload
def CefPostTask(threadId: cef_thread_id_t, task: CefTask | None, /) -> bool:
    """
    Post a task for execution on the specified thread. Equivalent to
    using CefTaskRunner::GetForThread(threadId)->PostTask(task).
    """

# wrapper/cef_closure_task.h adds this overload, Python keeps all of a function's overloads in one file.
@overload
def CefPostTask(threadId: cef_thread_id_t, closure: Callable[[], object], /) -> bool:
    """
    Post a base::[Once|Repeating]Closure for execution on the specified thread.
    """

@overload
def CefPostDelayedTask(threadId: cef_thread_id_t, task: CefTask | None, delay_ms: int, /) -> bool:
    """
    Post a task for delayed execution on the specified thread. Equivalent to
    using CefTaskRunner::GetForThread(threadId)->PostDelayedTask(task,
    delay_ms).
    """

# wrapper/cef_closure_task.h adds this overload, Python keeps all of a function's overloads in one file.
@overload
def CefPostDelayedTask(
    threadId: cef_thread_id_t, closure: Callable[[], object], delay_ms: int, /
) -> bool:
    """
    Post a base::[Once|Repeating]Closure for delayed execution on the specified
    thread.
    """
