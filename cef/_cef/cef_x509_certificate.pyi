# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .cef_values import CefBinaryValue
from .internal.cef_time_wrappers import CefBaseTime

class CefX509CertPrincipal:
    """
    Class representing the issuer or subject field of an X.509 certificate.
    """

    def GetDisplayName(self, /) -> str:
        """
        Returns a name that can be used to represent the issuer. It tries in this
        order: Common Name (CN), Organization Name (O) and Organizational Unit
        Name (OU) and returns the first non-empty one found.
        """

    def GetCommonName(self, /) -> str:
        """
        Returns the common name.
        """

    def GetLocalityName(self, /) -> str:
        """
        Returns the locality name.
        """

    def GetStateOrProvinceName(self, /) -> str:
        """
        Returns the state or province name.
        """

    def GetCountryName(self, /) -> str:
        """
        Returns the country name.
        """

    def GetOrganizationNames(self, names: list[str], /) -> None:
        """
        Retrieve the list of organization names.
        """

    def GetOrganizationUnitNames(self, names: list[str], /) -> None:
        """
        Retrieve the list of organization unit names.
        """

class CefX509Certificate:
    """
    Class representing a X.509 certificate.
    """

    IssuerChainBinaryList: TypeAlias = list[CefBinaryValue]

    def GetSubject(self, /) -> CefX509CertPrincipal | None:
        """
        Returns the subject of the X.509 certificate. For HTTPS server
        certificates this represents the web server.  The common name of the
        subject should match the host name of the web server.
        """

    def GetIssuer(self, /) -> CefX509CertPrincipal | None:
        """
        Returns the issuer of the X.509 certificate.
        """

    def GetSerialNumber(self, /) -> CefBinaryValue | None:
        """
        Returns the DER encoded serial number for the X.509 certificate. The value
        possibly includes a leading 00 byte.
        """

    def GetValidStart(self, /) -> CefBaseTime:
        """
        Returns the date before which the X.509 certificate is invalid.
        CefBaseTime.GetTimeT() will return 0 if no date was specified.
        """

    def GetValidExpiry(self, /) -> CefBaseTime:
        """
        Returns the date after which the X.509 certificate is invalid.
        CefBaseTime.GetTimeT() will return 0 if no date was specified.
        """

    def GetDEREncoded(self, /) -> CefBinaryValue | None:
        """
        Returns the DER encoded data for the X.509 certificate.
        """

    def GetPEMEncoded(self, /) -> CefBinaryValue | None:
        """
        Returns the PEM encoded data for the X.509 certificate.
        """

    def GetIssuerChainSize(self, /) -> int:
        """
        Returns the number of certificates in the issuer chain.
        If 0, the certificate is self-signed.
        """

    def GetDEREncodedIssuerChain(self, chain: list[CefBinaryValue], /) -> None:
        """
        Returns the DER encoded data for the certificate issuer chain.
        If we failed to encode a certificate in the chain it is still
        present in the array but is an empty string.
        """

    def GetPEMEncodedIssuerChain(self, chain: list[CefBinaryValue], /) -> None:
        """
        Returns the PEM encoded data for the certificate issuer chain.
        If we failed to encode a certificate in the chain it is still
        present in the array but is an empty string.
        """
