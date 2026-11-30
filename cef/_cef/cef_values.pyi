# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias
from typing_extensions import Buffer
from .internal.cef_types import cef_value_type_t

class CefValue:
    """
    Class that wraps other data value types. Complex types (binary, dictionary
    and list) will be referenced but not owned by this object. Can be used on
    any process and thread.
    """

    @staticmethod
    def Create() -> CefValue | None:
        """
        Creates a new object.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if the underlying data is valid. This will always be true for
        simple types. For complex types (binary, dictionary and list) the
        underlying data may become invalid if owned by another object (e.g. list
        or dictionary) and that other object is then modified or destroyed. This
        value object can be re-used by calling Set*() even if the underlying data
        is invalid.
        """

    def IsOwned(self, /) -> bool:
        """
        Returns true if the underlying data is owned by another object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the underlying data is read-only. Some APIs may expose
        read-only objects.
        """

    def IsSame(self, that: CefValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have the same underlying
        data. If true modifications to this object will also affect |that| object
        and vice-versa.
        """

    def IsEqual(self, that: CefValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have an equivalent
        underlying value but are not necessarily the same object.
        """

    def Copy(self, /) -> CefValue | None:
        """
        Returns a copy of this object. The underlying data will also be copied.
        """

    def GetType(self, /) -> cef_value_type_t:
        """
        Returns the underlying value type.
        """

    def GetBool(self, /) -> bool:
        """
        Returns the underlying value as type bool.
        """

    def GetInt(self, /) -> int:
        """
        Returns the underlying value as type int.
        """

    def GetDouble(self, /) -> float:
        """
        Returns the underlying value as type double.
        """

    def GetString(self, /) -> str:
        """
        Returns the underlying value as type string.
        """

    def GetBinary(self, /) -> CefBinaryValue | None:
        """
        Returns the underlying value as type binary. The returned reference may
        become invalid if the value is owned by another object or if ownership is
        transferred to another object in the future. To maintain a reference to
        the value after assigning ownership to a dictionary or list pass this
        object to the SetValue() method instead of passing the returned reference
        to SetBinary().
        """

    def GetDictionary(self, /) -> CefDictionaryValue | None:
        """
        Returns the underlying value as type dictionary. The returned reference
        may become invalid if the value is owned by another object or if ownership
        is transferred to another object in the future. To maintain a reference to
        the value after assigning ownership to a dictionary or list pass this
        object to the SetValue() method instead of passing the returned reference
        to SetDictionary().
        """

    def GetList(self, /) -> CefListValue | None:
        """
        Returns the underlying value as type list. The returned reference may
        become invalid if the value is owned by another object or if ownership is
        transferred to another object in the future. To maintain a reference to
        the value after assigning ownership to a dictionary or list pass this
        object to the SetValue() method instead of passing the returned reference
        to SetList().
        """

    def SetNull(self, /) -> bool:
        """
        Sets the underlying value as type null. Returns true if the value was set
        successfully.
        """

    def SetBool(self, value: bool, /) -> bool:
        """
        Sets the underlying value as type bool. Returns true if the value was set
        successfully.
        """

    def SetInt(self, value: int, /) -> bool:
        """
        Sets the underlying value as type int. Returns true if the value was set
        successfully.
        """

    def SetDouble(self, value: float, /) -> bool:
        """
        Sets the underlying value as type double. Returns true if the value was
        set successfully.
        """

    def SetString(self, value: str, /) -> bool:
        """
        Sets the underlying value as type string. Returns true if the value was
        set successfully.
        """

    def SetBinary(self, value: CefBinaryValue | None, /) -> bool:
        """
        Sets the underlying value as type binary. Returns true if the value was
        set successfully. This object keeps a reference to |value| and ownership
        of the underlying data remains unchanged.
        """

    def SetDictionary(self, value: CefDictionaryValue | None, /) -> bool:
        """
        Sets the underlying value as type dict. Returns true if the value was set
        successfully. This object keeps a reference to |value| and ownership of
        the underlying data remains unchanged.
        """

    def SetList(self, value: CefListValue | None, /) -> bool:
        """
        Sets the underlying value as type list. Returns true if the value was set
        successfully. This object keeps a reference to |value| and ownership of
        the underlying data remains unchanged.
        """

class CefBinaryValue:
    """
    Class representing a binary value. Can be used on any process and thread.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...
    @staticmethod
    def Create(data: Buffer, data_size: int, /) -> CefBinaryValue | None:
        """
        Creates a new object that is not owned by any other object. The specified
        |data| will be copied.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. This object may become invalid if
        the underlying data is owned by another object (e.g. list or dictionary)
        and that other object is then modified or destroyed. Do not call any other
        methods if this method returns false.
        """

    def IsOwned(self, /) -> bool:
        """
        Returns true if this object is currently owned by another object.
        """

    def IsSame(self, that: CefBinaryValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have the same underlying
        data.
        """

    def IsEqual(self, that: CefBinaryValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have an equivalent
        underlying value but are not necessarily the same object.
        """

    def Copy(self, /) -> CefBinaryValue | None:
        """
        Returns a copy of this object. The data in this object will also be
        copied.
        """

    def GetRawData(self, /) -> memoryview:
        """
        Returns a pointer to the beginning of the memory block.
        The returned pointer is valid as long as the CefBinaryValue is alive.
        """

    def GetSize(self, /) -> int:
        """
        Returns the data size.
        """

    def GetData(self, buffer: Buffer, buffer_size: int, data_offset: int, /) -> int:
        """
        Read up to |buffer_size| number of bytes into |buffer|. Reading begins at
        the specified byte |data_offset|. Returns the number of bytes read.
        """

class CefDictionaryValue:
    """
    Class representing a dictionary value. Can be used on any process and
    thread.
    """

    KeyList: TypeAlias = list[str]
    @staticmethod
    def Create() -> CefDictionaryValue | None:
        """
        Creates a new object that is not owned by any other object.
        """

