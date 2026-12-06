# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_browser import CefBrowser
from .cef_frame import CefFrame
from .internal.cef_types import cef_permission_request_result_t

class CefMediaAccessCallback:
    """
    Callback interface used for asynchronous continuation of media access
    permission requests.
    """

    def Continue(self, allowed_permissions: int, /) -> None:
        """
        Call to allow or deny media access. If this callback was initiated in
        response to a getUserMedia (indicated by
        CEF_MEDIA_PERMISSION_DEVICE_AUDIO_CAPTURE and/or
        CEF_MEDIA_PERMISSION_DEVICE_VIDEO_CAPTURE being set) then
        |allowed_permissions| must match |required_permissions| passed to
        OnRequestMediaAccessPermission.
        """

    def Cancel(self, /) -> None:
        """
        Cancel the media access request.
        """

class CefPermissionPromptCallback:
    """
    Callback interface used for asynchronous continuation of permission prompts.
    """

    def Continue(self, result: cef_permission_request_result_t, /) -> None:
        """
        Complete the permissions request with the specified |result|.
        """

class CefPermissionHandler:
    """
    Implement this interface to handle events related to permission requests.
    The methods of this class will be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnRequestMediaAccessPermission(
        self,
        browser: CefBrowser,
        frame: CefFrame,
        requesting_origin: str,
        requested_permissions: int,
        callback: CefMediaAccessCallback,
        /,
    ) -> bool:
        """
        Called when a page requests permission to access media.
        |requesting_origin| is the URL origin requesting permission.
        |requested_permissions| is a combination of values from
        cef_media_access_permission_types_t that represent the requested
        permissions. Return true and call CefMediaAccessCallback methods either in
        this method or at a later time to continue or cancel the request. Return
        false to proceed with default handling. With Chrome style, default
        handling will display the permission request UI. With Alloy style,
        default handling will deny the request. This method will not be called if
        the "--enable-media-stream" command-line switch is used to grant all
        permissions.
        """

    def OnShowPermissionPrompt(
        self,
        browser: CefBrowser,
        prompt_id: int,
        requesting_origin: str,
        requested_permissions: int,
        callback: CefPermissionPromptCallback,
        /,
    ) -> bool:
        """
        Called when a page should show a permission prompt. |prompt_id| uniquely
        identifies the prompt. |requesting_origin| is the URL origin requesting
        permission. |requested_permissions| is a combination of values from
        cef_permission_request_types_t that represent the requested permissions.
        Return true and call CefPermissionPromptCallback::Continue either in this
        method or at a later time to continue or cancel the request. Return false
        to proceed with default handling. With Chrome style, default handling will
        display the permission prompt UI. With Alloy style, default handling is
        CEF_PERMISSION_RESULT_IGNORE.
        """

    def OnDismissPermissionPrompt(
        self, browser: CefBrowser, prompt_id: int, result: cef_permission_request_result_t, /
    ) -> None:
        """
        Called when a permission prompt handled via OnShowPermissionPrompt is
        dismissed. |prompt_id| will match the value that was passed to
        OnShowPermissionPrompt. |result| will be the value passed to
        CefPermissionPromptCallback::Continue or CEF_PERMISSION_RESULT_IGNORE if
        the dialog was dismissed for other reasons such as navigation, browser
        closure, etc. This method will not be called if OnShowPermissionPrompt
        returned false for |prompt_id|.
        """
