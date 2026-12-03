# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import overload

class CefString:
    """
    CEF string classes can convert between all supported string types. For
    example, the CefStringWide class uses wchar_t as the underlying character
    type and provides two approaches for converting data to/from a UTF8 string
    (std::string).

    1. Implicit conversion using the assignment operator overload.
    <pre>
      CefStringWide aCefString;
      std::string aUTF8String;
      aCefString = aUTF8String; // Assign std::string to CefStringWide
      aUTF8String = aCefString; // Assign CefStringWide to std::string
    </pre>

    2. Explicit conversion using the FromString/ToString methods.
    <pre>
      CefStringWide aCefString;
      std::string aUTF8String;
      aCefString.FromString(aUTF8String); // Assign std::string to CefStringWide
      aUTF8String = aCefString.ToString(); // Assign CefStringWide to
      std::string
    </pre>

    Conversion will only occur if the assigned value is a different string type.
    Assigning a std::string to a CefStringUTF8, for example, will copy the data
    without performing a conversion.

    CEF string classes are safe for reading from multiple threads but not for
    modification. It is the user's responsibility to provide synchronization if
    modifying CEF strings from multiple threads.
    """

    value: str

    @overload
    def __init__(self, /) -> None:
        """
        Default constructor.
        """
    @overload
    def __init__(self, str: str, /) -> None:
        """
        Create a new string from an existing string. Data will always be copied.
        """
    def length(self, /) -> int:
        """
        Return the length of the string data.
        """

    def size(self, /) -> int:
        """
        Return the length of the string data.
        """

    def empty(self, /) -> bool:
        """
        Returns true if the string is empty.
        """

    def compare(self, str: str, /) -> int:
        """
        Compare this string to the specified string.
        """

    def clear(self, /) -> None:
        """
        Clear the string data.
        """

    def swap(self, str: CefString, /) -> None:
        """
        Swap this string's contents with the specified string.
        """

    def IsOwner(self, /) -> bool:
        """
        Returns true if this class owns the underlying string structure.
        """

    def FromASCII(self, str: str, /) -> bool:
        """
        Set this string's data from an existing ASCII string. Data will be always
        copied. Translation will occur if necessary based on the underlying string
        type.
        """

    def ToString(self, /) -> str:
        """
        Return this string's data as a std::string. Translation will occur if
        necessary based on the underlying string type.
        """

    def FromString(self, str: str, /) -> bool:
        """
        Set this string's data from an existing std::string. Data will be always
        copied. Translation will occur if necessary based on the underlying string
        type.
        """

    def ToWString(self, /) -> str:
        """
        Return this string's data as a std::wstring. Translation will occur if
        necessary based on the underlying string type.
        """

    def FromWString(self, str: str, /) -> bool:
        """
        Set this string's data from an existing std::wstring. Data will be always
        copied. Translation will occur if necessary based on the underlying string
        type.
        """

    def ToString16(self, /) -> str:
        """
        Return this string's data as a string16. Translation will occur if
        necessary based on the underlying string type.
        """

    def FromString16(self, str: str, /) -> bool:
        """
        Set this string's data from an existing string16. Data will be always
        copied. Translation will occur if necessary based on the underlying string
        type.
        """
