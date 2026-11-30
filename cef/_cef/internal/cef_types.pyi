# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import enum
from typing import Final, overload
from ..internal.cef_time_wrappers import CefBaseTime
from ..internal.cef_types_wrappers import CefPoint, CefRect, CefSize

class cef_log_severity_t(enum.IntEnum):
    """
    Log severity levels.
    """

    LOGSEVERITY_DEFAULT = 0
    """
    Default logging (currently INFO logging).
    """

    LOGSEVERITY_VERBOSE = 1
    """
    Verbose logging.
    """

    LOGSEVERITY_DEBUG = 1
    """
    DEBUG logging.
    """

    LOGSEVERITY_INFO = 2
    """
    INFO logging.
    """

    LOGSEVERITY_WARNING = 3
    """
    WARNING logging.
    """

    LOGSEVERITY_ERROR = 4
    """
    ERROR logging.
    """

    LOGSEVERITY_FATAL = 5
    """
    FATAL logging.
    """

    LOGSEVERITY_DISABLE = 99
    """
    Disable logging to file for all messages, and to stderr for messages with
    severity less than FATAL.
    """

LOGSEVERITY_DEFAULT: Final = cef_log_severity_t.LOGSEVERITY_DEFAULT
LOGSEVERITY_VERBOSE: Final = cef_log_severity_t.LOGSEVERITY_VERBOSE
LOGSEVERITY_DEBUG: Final = cef_log_severity_t.LOGSEVERITY_DEBUG
LOGSEVERITY_INFO: Final = cef_log_severity_t.LOGSEVERITY_INFO
LOGSEVERITY_WARNING: Final = cef_log_severity_t.LOGSEVERITY_WARNING
LOGSEVERITY_ERROR: Final = cef_log_severity_t.LOGSEVERITY_ERROR
LOGSEVERITY_FATAL: Final = cef_log_severity_t.LOGSEVERITY_FATAL
LOGSEVERITY_DISABLE: Final = cef_log_severity_t.LOGSEVERITY_DISABLE

class cef_log_items_t(enum.IntFlag):
    """
    Log items prepended to each log line.
    """

    LOG_ITEMS_DEFAULT = 0
    """
    Prepend the default list of items.
    """

    LOG_ITEMS_NONE = 1
    """
    Prepend no items.
    """

    LOG_ITEMS_FLAG_PROCESS_ID = 2
    """
    Prepend the process ID.
    """

    LOG_ITEMS_FLAG_THREAD_ID = 4
    """
    Prepend the thread ID.
    """

    LOG_ITEMS_FLAG_TIME_STAMP = 8
    """
    Prepend the timestamp.
    """

    LOG_ITEMS_FLAG_TICK_COUNT = 16
    """
    Prepend the tickcount.
    """

LOG_ITEMS_DEFAULT: Final = cef_log_items_t.LOG_ITEMS_DEFAULT
LOG_ITEMS_NONE: Final = cef_log_items_t.LOG_ITEMS_NONE
LOG_ITEMS_FLAG_PROCESS_ID: Final = cef_log_items_t.LOG_ITEMS_FLAG_PROCESS_ID
LOG_ITEMS_FLAG_THREAD_ID: Final = cef_log_items_t.LOG_ITEMS_FLAG_THREAD_ID
LOG_ITEMS_FLAG_TIME_STAMP: Final = cef_log_items_t.LOG_ITEMS_FLAG_TIME_STAMP
LOG_ITEMS_FLAG_TICK_COUNT: Final = cef_log_items_t.LOG_ITEMS_FLAG_TICK_COUNT

class cef_state_t(enum.IntEnum):
    """
    Represents the state of a setting.
    """

    STATE_DEFAULT = 0
    """
    Use the default state for the setting.
    """

    STATE_ENABLED = 1
    """
    Enable or allow the setting.
    """

    STATE_DISABLED = 2
    """
    Disable or disallow the setting.
    """

STATE_DEFAULT: Final = cef_state_t.STATE_DEFAULT
STATE_ENABLED: Final = cef_state_t.STATE_ENABLED
STATE_DISABLED: Final = cef_state_t.STATE_DISABLED

class cef_errorcode_t(enum.IntEnum):
    """
    Supported error code values. For the complete list of error values see
    "include/base/internal/cef_net_error_list.h".
    """

    ERR_NONE = 0
    """
    No error.
    """

    ERR_IO_PENDING = -1
    """
    An asynchronous IO operation is not yet complete.  This usually does not
    indicate a fatal error.  Typically this error will be generated as a
    notification to wait for some external notification that the IO operation
    finally completed.
    """

    ERR_FAILED = -2
    """
    A generic failure occurred.
    """

    ERR_ABORTED = -3
    """
    An operation was aborted (due to user action).
    """

    ERR_INVALID_ARGUMENT = -4
    """
    An argument to the function is incorrect.
    """

    ERR_INVALID_HANDLE = -5
    """
    The handle or file descriptor is invalid.
    """

    ERR_FILE_NOT_FOUND = -6
    """
    The file or directory cannot be found.
    """

    ERR_TIMED_OUT = -7
    """
    An operation timed out.
    """

    ERR_FILE_TOO_BIG = -8
    """
    The file is too large.
    """

    ERR_UNEXPECTED = -9
    """
    An unexpected error.  This may be caused by a programming mistake or an
    invalid assumption.
    """

    ERR_ACCESS_DENIED = -10
    """
    Permission to access a resource, other than the network, was denied.
    """

    ERR_NOT_IMPLEMENTED = -11
    """
    The operation failed because of unimplemented functionality.
    """

    ERR_INSUFFICIENT_RESOURCES = -12
    """
    There were not enough resources to complete the operation.
    """

    ERR_OUT_OF_MEMORY = -13
    """
    Memory allocation failed.
    """

    ERR_UPLOAD_FILE_CHANGED = -14
    """
    The file upload failed because the file's modification time was different
    from the expectation.
    """

    ERR_SOCKET_NOT_CONNECTED = -15
    """
    The socket is not connected.
    """

