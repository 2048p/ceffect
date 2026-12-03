# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias
from typing_extensions import Buffer
from .internal.cef_types import cef_postdataelement_type_t, cef_referrer_policy_t, cef_resource_type_t, cef_transition_type_t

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

