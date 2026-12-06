# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_x509_certificate import CefX509Certificate
from .internal.cef_types import cef_cert_status_t, cef_ssl_content_status_t, cef_ssl_version_t

class CefSSLStatus:
    """
    Class representing the SSL information for a navigation entry.
    """

    def IsSecureConnection(self, /) -> bool:
        """
        Returns true if the status is related to a secure SSL/TLS connection.
        """

    def GetCertStatus(self, /) -> cef_cert_status_t:
        """
        Returns a bitmask containing any and all problems verifying the server
        certificate.
        """

    def GetSSLVersion(self, /) -> cef_ssl_version_t:
        """
        Returns the SSL version used for the SSL connection.
        """

    def GetContentStatus(self, /) -> cef_ssl_content_status_t:
        """
        Returns a bitmask containing the page security content status.
        """

    def GetX509Certificate(self, /) -> CefX509Certificate | None:
        """
        Returns the X.509 certificate.
        """
