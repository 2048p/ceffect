# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_x509_certificate import CefX509Certificate
from .internal.cef_types import cef_cert_status_t

class CefSSLInfo:
    """
    Class representing SSL information.
    """

    def GetCertStatus(self, /) -> cef_cert_status_t:
        """
        Returns a bitmask containing any and all problems verifying the server
        certificate.
        """

    def GetX509Certificate(self, /) -> CefX509Certificate | None:
        """
        Returns the X.509 certificate.
        """

def CefIsCertStatusError(status: cef_cert_status_t, /) -> bool:
    """
    Returns true if the certificate status represents an error.
    """
