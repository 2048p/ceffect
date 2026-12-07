# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from typing_extensions import Buffer

from .internal.cef_types import (
    cef_postdataelement_type_t,
    cef_referrer_policy_t,
    cef_resource_type_t,
    cef_transition_type_t,
)

class CefRequest:
    """
    Class used to represent a web request. The methods of this class may be
    called on any thread.
    """

    HeaderMap: TypeAlias = list[tuple[str, str]]
    ReferrerPolicy: TypeAlias = cef_referrer_policy_t
    ResourceType: TypeAlias = cef_resource_type_t
    TransitionType: TypeAlias = cef_transition_type_t

    @staticmethod
    def Create() -> CefRequest:
        """
        Create a new CefRequest object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if this object is read-only.
        """

    def GetURL(self, /) -> str:
        """
        Get the fully qualified URL.
        """

    def SetURL(self, url: str, /) -> None:
        """
        Set the fully qualified URL.
        """

    def GetMethod(self, /) -> str:
        """
        Get the request method type. The value will default to POST if post data
        is provided and GET otherwise.
        """

    def SetMethod(self, method: str, /) -> None:
        """
        Set the request method type.
        """

    def SetReferrer(self, referrer_url: str, policy: cef_referrer_policy_t, /) -> None:
        """
        Set the referrer URL and policy. If non-empty the referrer URL must be
        fully qualified with an HTTP or HTTPS scheme component. Any username,
        password or ref component will be removed.
        """

    def GetReferrerURL(self, /) -> str:
        """
        Get the referrer URL.
        """

    def GetReferrerPolicy(self, /) -> cef_referrer_policy_t:
        """
        Get the referrer policy.
        """

    def GetPostData(self, /) -> CefPostData | None:
        """
        Get the post data.
        """

    def SetPostData(self, postData: CefPostData | None, /) -> None:
        """
        Set the post data.
        """

    def GetHeaderMap(self, headerMap: list[tuple[str, str]], /) -> None:
        """
        Get the header values. Will not include the Referer value if any.
        """

    def SetHeaderMap(self, headerMap: list[tuple[str, str]], /) -> None:
        """
        Set the header values. If a Referer value exists in the header map it will
        be removed and ignored.
        """

    def GetHeaderByName(self, name: str, /) -> str:
        """
        Returns the first header value for |name| or an empty string if not found.
        Will not return the Referer value if any. Use GetHeaderMap instead if
        |name| might have multiple values.
        """

    def SetHeaderByName(self, name: str, value: str, overwrite: bool, /) -> None:
        """
        Set the header |name| to |value|. If |overwrite| is true any existing
        values will be replaced with the new value. If |overwrite| is false any
        existing values will not be overwritten. The Referer value cannot be set
        using this method.
        """

    def Set(
        self,
        url: str,
        method: str,
        postData: CefPostData | None,
        headerMap: list[tuple[str, str]],
        /,
    ) -> None:
        """
        Set all values at one time.
        """

    def GetFlags(self, /) -> int:
        """
        Get the flags used in combination with CefURLRequest. See
        cef_urlrequest_flags_t for supported values.
        """

    def SetFlags(self, flags: int, /) -> None:
        """
        Set the flags used in combination with CefURLRequest.  See
        cef_urlrequest_flags_t for supported values.
        """

    def GetFirstPartyForCookies(self, /) -> str:
        """
        Get the URL to the first party for cookies used in combination with
        CefURLRequest.
        """

    def SetFirstPartyForCookies(self, url: str, /) -> None:
        """
        Set the URL to the first party for cookies used in combination with
        CefURLRequest.
        """

    def GetResourceType(self, /) -> cef_resource_type_t:
        """
        Get the resource type for this request. Only available in the browser
        process.
        """

    def GetTransitionType(self, /) -> cef_transition_type_t:
        """
        Get the transition type for this request. Only available in the browser
        process and only applies to requests that represent a main frame or
        sub-frame navigation.
        """

    def GetIdentifier(self, /) -> int:
        """
        Returns the globally unique identifier for this request or 0 if not
        specified. Can be used by CefResourceRequestHandler implementations in the
        browser process to track a single request across multiple callbacks.
        """

class CefPostData:
    """
    Class used to represent post data for a web request. The methods of this
    class may be called on any thread.
    """

    ElementVector: TypeAlias = list[CefPostDataElement]

    @staticmethod
    def Create() -> CefPostData:
        """
        Create a new CefPostData object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if this object is read-only.
        """

    def HasExcludedElements(self, /) -> bool:
        """
        Returns true if the underlying POST data includes elements that are not
        represented by this CefPostData object (for example, multi-part file
        upload data). Modifying CefPostData objects with excluded elements may
        result in the request failing.
        """

    def GetElementCount(self, /) -> int:
        """
        Returns the number of existing post data elements.
        """

    def GetElements(self, elements: list[CefPostDataElement], /) -> None:
        """
        Retrieve the post data elements.
        """

    def RemoveElement(self, element: CefPostDataElement | None, /) -> bool:
        """
        Remove the specified post data element.  Returns true if the removal
        succeeds.
        """

    def AddElement(self, element: CefPostDataElement | None, /) -> bool:
        """
        Add the specified post data element.  Returns true if the add succeeds.
        """

    def RemoveElements(self, /) -> None:
        """
        Remove all existing post data elements.
        """

class CefPostDataElement:
    """
    Class used to represent a single element in the request post data. The
    methods of this class may be called on any thread.
    """

    Type: TypeAlias = cef_postdataelement_type_t

    @staticmethod
    def Create() -> CefPostDataElement:
        """
        Create a new CefPostDataElement object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if this object is read-only.
        """

    def SetToEmpty(self, /) -> None:
        """
        Remove all contents from the post data element.
        """

    def SetToFile(self, fileName: str, /) -> None:
        """
        The post data element will represent a file.
        """

    def SetToBytes(self, size: int, bytes: Buffer, /) -> None:
        """
        The post data element will represent bytes.  The bytes passed
        in will be copied.
        """

    def GetType(self, /) -> cef_postdataelement_type_t:
        """
        Return the type of this post data element.
        """

    def GetFile(self, /) -> str:
        """
        Return the file name.
        """

    def GetBytesCount(self, /) -> int:
        """
        Return the number of bytes.
        """

    def GetBytes(self, size: int, bytes: Buffer, /) -> int:
        """
        Read up to |size| bytes into |bytes| and return the number of bytes
        actually read.
        """
